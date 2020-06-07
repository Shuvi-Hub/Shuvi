import asyncio

import discord
from discord import Member

import Changeble


async def userinfo(message):
    args = message.content.split(' ')
    if len(args) >= 2:
        if args[1].startswith('<') or args[1].isdigit():
            id: str = args[1].__str__().replace('<@', '').replace('>', '').replace('!', '')
            member: Member = discord.utils.find(lambda m: id in str(m.id), message.guild.members)
            if member is None:
                message = await message.channel.send(embed=discord.Embed(description='Es tut mir leid, aber anscheinend'
                                                                                     ' exestirt niemand auf dem Server'
                                                                                     f' mit der ID {id}',
                                                                         colour=Changeble.error_color))
                await asyncio.sleep(3)
                await message.delete()
            else:
                await Embed_Builder(member, message)
        else:
            member: Member = discord.utils.find(lambda m: args[1] in m.name, message.guild.members)
            if member is None:
                Name = args[1:].__str__()[1:-1].replace("'", '').replace(',', '')
                embed = discord.Embed(description=f'Es tut mir leid, aber anscheinend exestirt {Name} nicht',
                                      colour=Changeble.error_color)
                message = await message.channel.send(embed=embed)
                await asyncio.sleep(3)
                await message.delete()
            else:
                await Embed_Builder(member, message)
    else:
        id: int = message.author.id
        member: Member = discord.utils.find(lambda m: str(id) in str(m.id), message.guild.members)
        await Embed_Builder(member, message)


async def Embed_Builder(member, message):
    print(member.mobile_status)
    print(member.is_on_mobile())
    mobile = ''
    async with message.channel.typing():
        await asyncio.sleep(3)
    embed = discord.Embed(title=f'Das sind alle Infos die ich über {member.name} finden konnte',
                          description='mehr wird kommen', color=Changeble.userinfo_colour)
    embed.add_field(name='Nutzername:', value=member.name, inline=False)
    embed.add_field(name='Tag:', value='#' + member.discriminator, inline=False)
    embed.add_field(name='ID:', value=member.id, inline=False)
    if member.bot is True:
        embed.add_field(name='Bot?', value=f'Ja, {member.name} ist ein **BOT**', inline=False)
    else:
        embed.add_field(name='Bot?', value=f'Nein, {member.name} ist **KEIN BOT**', inline=False)
    if member.is_on_mobile() is True:
        mobile = f'Ja, {member.name} ist am handy'
    elif member.desktop_status == 'online':
        mobile = f'Ja, {member.name} ist am PC'
    elif member.web_status == 'online':
        mobile = f'Ja, {member.name} benutzt Discord im Web browser'
    elif member.status == 'offline':
        mobile = 'Ne, offline'
    if mobile == '':
        mobile = 'kann ich nicht so genau sagen...'
    embed.add_field(name='Ist gerade Online??', value=mobile, inline=False)
    if member.activity is not None:
        if member.bot is False:
            if member.activity.name is None:
                member.activity.name = '`Kann ich nicht lesen`'
            if member.activity.type == discord.ActivityType.listening:
                if member.activity.title is None:
                    member.activity.title = '`Kann ich nicht lesen`'
                if member.activity.album is None:
                    member.activity.album = '`Kann ich nicht lesen`'
                if member.activity.duration:
                    member.activity.duration = '`Kann ich nicht lesen`'
                if member.activity.album_cover_url:
                    member.activity.album_cover_url = 'https://cdn.discordapp.com/embed/avatars/0.png'
                embed.add_field(name='Hört gerade:', value=f'über  {member.activity.name}\r\n'
                                                           f'"{member.activity.title}" aus "{member.activity.album}"\r\n an'
                                                           f'Länge: {member.activity.duration}\r\n'
                                                           f'Seit: {member.activity.start.strftime("%d/%m/%Y, %H:%M:%S")}.'
                                                            '\r\n'
                                                            'Album Coveer: `siehe unten`', inline=False)
                embed.set_image(url=member.activity.album_cover_url)
            if member.activity.type == discord.ActivityType.playing:
                embed.add_field(name='Spielt gerade:', value=f'{member.activity.name}\r\n'
                                                           f'Seit {member.activity.start.strftime("%d/%m/%Y, %H:%M:%S")}',
                                inline=False)
            if member.activity.type == discord.ActivityType.streaming:
                if member.activity.game is None:
                    member.activity.game = '`Kann ich nicht lesen`'
                if member.activity.platform is None:
                    member.activity.platform = '`Kann ich nicht lesen`'
                if member.activity.twitch_name is None:
                    member.activity.twitch_name = '`Kann ich nicht lesen`'
                embed.add_field(name='Streamt gerade:', value=f'{member.activity.game}\r\n'
                                                           f'Seit {member.activity.start.strftime("%d/%m/%Y, %H:%M:%S")}'
                                                           f'Platform: {member.activity.platform}'
                                                           f'Twitch Name: {member.activity.twitch_name}',
                                inline=False)
            if member.activity.type == discord.ActivityType.custom:
                embed.add_field(name='aktueller Custom Status:', value=f'{member.activity.name}\r\n',
                                inline=False)
        else:
            embed.add_field(name='aktueller Custom status:', value=member.activity.name, inline=False)
    if member.premium_since is not None:
        embed.add_field(name='Unterstützt diesen Server setit:', value=member.premium_since.strftime
                        ('%d/%m/%Y, %H:%M:%S'), inline=False)
    else:
        embed.add_field(name='Unterstützt den server:', value='Nicht', inline=False)
    embed.add_field(name='Stolzes mitglied auf dem Server seit:',
                    value=member.joined_at.strftime('%d/%m/%Y, %H:%M:%S'), inline=True)
    embed.add_field(name='Benutzt Discord seit:',
                    value=member.created_at.strftime('%d/%m/%Y, %H:%M:%S'), inline=True)
    rollen: str = ''
    for role in member.roles:
        if not role.is_default():
            rollen += f'{role.mention}\r\n'
    if rollen != '':
        embed.add_field(name='Rollen', value=rollen, inline=True)
    embed.set_thumbnail(url=member.avatar_url)
    embed.set_footer(text=Changeble.syntax + 'userinfo [user/ID] | Ps: Ich gebe keine genaueren Daten was die aktivitet'
                                             ' eines bots angeht')
    await message.channel.send(embed=embed)
