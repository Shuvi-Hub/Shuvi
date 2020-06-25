import asyncio

import discord
from discord import Member

import Changeble


async def kick(message, root):
    try:
        if message.author.guild_permissions.kick_members or root is True:
            args = message.content.split(' ')
            if len(args) == 2:
                if args[1].isdigit() or args[1].startswith('<'):
                    id: str = args[1].__str__().replace('<@', '').replace('>', '').replace('!', '')
                    member: Member = discord.utils.find(lambda m: id in str(m.id), message.guild.members)
                else:
                    member: Member = discord.utils.find(lambda m: args[1] in m.name, message.guild.members)
                if not member:
                    pass
                    #member: Member = discord.utils.find(lambda m: args[1] in m.nick, message.guild.members)
                if member:
                    await member.kick()
                else:
                    await message.channel.send(
                        embed=discord.Embed(description=f'Ich glaube {args[1:]} exestirt gernicht...'
                                            , colour=Changeble.apply_color)
                        , delete_after=5)
                async with message.channel.typing():
                    await asyncio.sleep(2)
                await message.channel.send(embed=discord.Embed(description=f'Ich habe {member.name} rausgeschmissen. Sowwy TwT'
                                                               , colour=Changeble.apply_color)
                                           , delete_after=5)
            elif args <= 1:
                async with message.channel.typing():
                    await asyncio.sleep(2)
                await message.channel.send(embed=discord.Embed(description=f'{message.author.mention}, du hast mir nicht gesagt wen ich kicken soll!'
                                                               , colour=Changeble.error_color), delete_after=5)
        else:
            async with message.channel.typing():
                await asyncio.sleep(2)
            await message.channel.send(embed=discord.Embed(description=f'Upsi... Ich glaube du darfst das gernicht, {message.author.name}.\r\n'
                                                                      'Wieso willst du den jemanden kicken obwohl du es selber nicht darfst?\r\n'
                                                                      'Ich bin **NICHT** dein Werkzeug!!!\r\n'
                                                                      '\r\n'
                                                                      'Ich darf nur von admins (oder alle die die kicken dürfen) und meinem Meiser'
                                                                      ' benutz werden!'
                                                            , colour=Changeble.error_color), delete_after=10)
    except discord.errors.Forbidden:
        try:
            await message.channel.send(embed=discord.Embed(description='Mir wurden leider die rechte von '
                                                                       f'{message.guild.owner.mention}'
                                                                       ' vorenthalten', colour=Changeble.error_color)
                                       , delete_after=5)
        except discord.errors.Forbidden:
            await message.guild.leave()
