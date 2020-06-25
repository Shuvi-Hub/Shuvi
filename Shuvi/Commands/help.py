import discord
import asyncio
import os

import Changeble


async def help(message, client=None):
    message.content = message.content.lower()
    args = message.content.split(' ')
    try:
        if len(args) <= 1:
            async with message.channel.typing():
                await asyncio.sleep(2)
                embed = discord.Embed(title='Alles was ich kann:', description='Alle momentan implementierten Befehle',
                                      color=Changeble.help_colour)
                embed.add_field(name='Server Verwaltung', value=Changeble.syntax + 'addGlobal\r\n'
                                                                + Changeble.syntax + 'ban [user/ID]\r\n'
                                                                + Changeble.syntax + 'clear [anzahl/all]\r\n'
                                                                + Changeble.syntax + 'kick [user/ID]\r\n'
                                                                + Changeble.syntax + 'removeGlobal\r\n'
                                                                + Changeble.syntax + 'unban [user/ID]\r\n', inline=False)
                embed.add_field(name='Fun', value='**Text**\r\n'
                                                  + Changeble.syntax + '8ball [Frage]\r\n'
                                                  + Changeble.syntax + 'say [Text den ich sagen soll]\r\n'
                                                                       '**Bilder**\r\n'
                                                  + Changeble.syntax + 'hentai [Danbooru_tag]\r\n'
                                                  + Changeble.syntax + 'pic [Danbooru_tag]\r\n'
                                                                       '**Audio\r\n**'
                                                  + Changeble.syntax + 'play [VC-name] [link]\r\n'
                                                  + Changeble.syntax + 'stop\r\n'
                                , inline=False)
                embed.add_field(name='Infos', value=Changeble.syntax + 'help [command]\r\n'
                                                    + Changeble.syntax + 'userinfo [user/ID]\r\n'
                                                    + Changeble.syntax + 'invite\r\n', inline=False)
                embed.set_footer(text=Changeble.syntax + 'help [command] für genauere Infos')
                await message.channel.send(embed=embed, delete_after=30)
        else:
            if args[1] == 'clear':
                async with message.channel.typing():
                    await asyncio.sleep(2)
                await message.channel.send(embed=discord.Embed(title='Der "clear" befehl',
                                                               description='```\r\n' +
                                                                           Changeble.syntax + 'clear [anzahl] oder "all"\r\n'
                                                                                              '\r\n'
                                                                                              'Bsp.:\r\n'
                                                                                              '\r\n'
                                                                           + Changeble.syntax + 'clear 3 -> Löscht nur 3 unangepinnte Narichten\r\n'
                                                                                                '```\r\n'
                                                               , color=Changeble.help_colour), delete_after=20)
                return
            if args[1] == 'kick':
                async with message.channel.typing():
                    await asyncio.sleep(2)
                await message.channel.send(embed=discord.Embed(title='Der "kick" befehl',
                                                               description='```\r\n' +
                                                                           Changeble.syntax + 'kick [user] oder [id]\r\n'
                                                                                              '\r\n'
                                                                                              'Besonderheit:\r\n'
                                                                                              'Wenn nur ein paar Buchstaben gegeben'
                                                                                              'sind wird nach der nächst bessten genauen '
                                                                                              'Übereinstimmung gesucht\r\n'
                                                                                              '\r\n'
                                                                                              'Bsp.:\r\n'
                                                                                              '\r\n'
                                                                           + Changeble.syntax + 'kick Sh -> kickt den nächsten der in seinem Namen '
                                                                                                'am Anfang "Sh" stehen hat\r\n '
                                                                                                '\r\n'
                                                                           + Changeble.syntax + f'kick {client.user.mention}'
                                                                                                '-> kickt devinitiv mich\r\n'
                                                                                                '\r\n'
                                                                           + Changeble.syntax + 'kick 670709834102079488'
                                                                                                ' -> wird auch mich devinitiv kicken\r\n```'
                                                               , color=Changeble.help_colour), delete_after=20)
                return
            if args[1] == 'ban':
                async with message.channel.typing():
                    await asyncio.sleep(2)
                await message.channel.send(embed=discord.Embed(title='Der "ban" befehl',
                                                               description='```\r\n' +
                                                                           Changeble.syntax + 'ban [user] oder [id]\r\n'
                                                                                              '\r\n'
                                                                                              'Besonderheit:\r\n'
                                                                                              'Wenn nur ein paar Buchstaben gegeben'
                                                                                              'sind wird nach der nächst bessten genauen '
                                                                                              'Übereinstimmung gesucht\r\n'
                                                                                              '\r\n'
                                                                                              'Bsp.:\r\n'
                                                                                              '\r\n'
                                                                           + Changeble.syntax + 'ban Sh -> kickt den nächsten der in seinem Namen '
                                                                                                'am Anfang "Sh" stehen hat\r\n '
                                                                                                '\r\n'
                                                                           + Changeble.syntax + f'ban {client.user.mention}'
                                                                                                '-> kickt devinitiv mich\r\n'
                                                                                                '\r\n'
                                                                           + Changeble.syntax + 'ban 670709834102079488'
                                                                                                ' -> wird auch mich devinitiv banen\r\n```'
                                                               , color=Changeble.help_colour), delete_after=20)
                return
            if args[1] == 'unban':
                async with message.channel.typing():
                    await asyncio.sleep(2)
                await message.channel.send(embed=discord.Embed(title='Der "unban" befehl',
                                                               description='```\r\n' +
                                                                           Changeble.syntax + 'unban [user] oder [id]\r\n'
                                                                                              '\r\n'
                                                                                              'Besonderheit:\r\n'
                                                                                              'Wenn nur ein paar Buchstaben gegeben'
                                                                                              'sind wird nach der nächst bessten genauen '
                                                                                              'Übereinstimmung gesucht\r\n'
                                                                                              '\r\n'
                                                                                              'Bsp.:\r\n'
                                                                                              '\r\n'
                                                                           + Changeble.syntax + 'unban Sh -> entbant den nächsten der in seinem'
                                                                                                ' Namen am Anfang "Sh" stehen hat\r\n '
                                                                                                '\r\n'
                                                                           + Changeble.syntax + 'unban 670709834102079488'
                                                                                                ' -> wird auch mich devinitiv entbanen\r\n```'
                                                               , color=Changeble.help_colour), delete_after=20)
                return
            if args[1] == 'say':
                async with message.channel.typing():
                    await asyncio.sleep(2)
                await message.channel.send(embed=discord.Embed(title='Der "say" befehl',
                                                               description='```\r\n' +
                                                                           Changeble.syntax + 'say [Text den ich sagen soll]\r\n'
                                                                                              '(Ps: wenn zeichen dem '
                                                                                              'Prefix entsprechen '
                                                                                              'dann wird dieser nicht'
                                                                                              ' mit angezeigt...)\r\n'
                                                                                              '\r\n'
                                                                                              'Bsp.:\r\n'
                                                                                              '\r\n'
                                                                           + Changeble.syntax + 'say Hi -> Ich werde Hi sagen\r\n```'
                                                               , color=Changeble.help_colour), delete_after=20)
                return
            if args[1] == '8ball':
                async with message.channel.typing():
                    await asyncio.sleep(2)
                await message.channel.send(embed=discord.Embed(title='Der "8ball" befehl',
                                                               description='```\r\n' +
                                                                           Changeble.syntax + '8ball [Frage die ich beandworten soll]\r\n'
                                                                                              '\r\n'
                                                                                              'Bsp.:\r\n'
                                                                                              '\r\n'
                                                                           + Changeble.syntax + '8ball Wird es heute regnen? -> Ich werde das 100%'
                                                                                                ' vertrauenswürdige Orakel befragen\r\n```'
                                                               , color=Changeble.help_colour), delete_after=20)
                return
            if args[1] == 'help':
                async with message.channel.typing():
                    await asyncio.sleep(2)
                await message.channel.send(embed=discord.Embed(title='Der "help" befehl',
                                                               description='```\r\n' +
                                                                           Changeble.syntax + 'help [command den ich erklären soll]\r\n'
                                                                                              '\r\n'
                                                                                              'Bsp.:\r\n'
                                                                                              '\r\n'
                                                                           + Changeble.syntax + 'help -> Ich werde alle befehle anzeigen\r\n'
                                                                           + Changeble.syntax + 'help help -> Ich werde dir den'
                                                                                                ' "help" befehl erklären\r\n'
                                                                                                '\r\n'
                                                                                                'Warum willst du das wissen??\r\n'
                                                                                                'du musst den Befehl doch'
                                                                                                ' kennen um hier her zu kommen...\r\n```'
                                                               , color=Changeble.help_colour), delete_after=20)
                return
            if args[1] == 'userinfo':
                async with message.channel.typing():
                    await asyncio.sleep(2)
                await message.channel.send(embed=discord.Embed(title='Der "userinfo" befehl',
                                                               description='```\r\n' +
                                                                           Changeble.syntax + 'userinfo [user] oder [ID]\r\n'
                                                                                              '\r\n'
                                                                                              'Besonderheit:\r\n'
                                                                                              'Wenn nur ein paar Buchstaben gegeben'
                                                                                              'sind wird nach der nächst bessten genauen '
                                                                                              'Übereinstimmung gesucht\r\n'
                                                                                              '\r\n'
                                                                                              'Bsp.:\r\n'
                                                                                              '\r\n'
                                                                           + Changeble.syntax + f'userinfo  {client.user.mention} ->'
                                                                                                ' Ich werde Infos über mich preisgeben\r\n'
                                                                           + Changeble.syntax + 'userinfo Sh -> Ich werde dir Infos über den'
                                                                                                ' nächsten der in seinem Namen am Anfang "Sh" stehen'
                                                                                                ' hat\r\n'
                                                                           + Changeble.syntax + 'userinfo 670709834102079488 ->'
                                                                                                ' Ich werde Infos über mich preisgeben\r\n```'
                                                               , color=Changeble.help_colour), delete_after=20)
                return
            if args[1] == 'addglobal':
                async with message.channel.typing():
                    await asyncio.sleep(2)
                await message.channel.send(embed=discord.Embed(title='Der "addGlobal" befehl',
                                                               description='```\r\n' +
                                                                           Changeble.syntax + 'addGlobal\r\n'
                                                                                              '\r\n'
                                                                                              'Bsp.:\r\n'
                                                                                              '\r\n'
                                                                           + Changeble.syntax + 'addGlobal ->'
                                                                                                ' Ich werde einen Global Chat für'
                                                                                                ' diesen Kannal erstellen\r\n```'
                                                               , color=Changeble.help_colour), delete_after=15)
                if args[1] == 'removeglobal':
                    async with message.channel.typing():
                        await asyncio.sleep(2)
                await message.channel.send(embed=discord.Embed(title='Der "removeGlobal" befehl',
                                                               description='```\r\n' +
                                                                           Changeble.syntax + 'removeGlobal\r\n'
                                                                                              '\r\n'
                                                                                              'Bsp.:\r\n'
                                                                                              '\r\n'
                                                                           + Changeble.syntax + 'removeGlobal ->'
                                                                                                ' Ich werde den (fals vorhabden) Global Chat für'
                                                                                                ' diesen Kannal entfernen\r\n```'
                                                               , color=Changeble.help_colour), delete_after=15)
                return
            if args[1] == 'hentai':
                async with message.channel.typing():
                    await asyncio.sleep(2)
                await message.channel.send(embed=discord.Embed(title='Der "hentai" befehl',
                                                               description='```\r\n' +
                                                                           Changeble.syntax + 'hentai [Danbooru_tag]\r\n'
                                                                                              '\r\n'
                                                                                              'Bsp.:\r\n'
                                                                                              '\r\n'
                                                                           + Changeble.syntax + 'hentai shuvi (no game no life) ->'
                                                                                                ' Ich werde hentai pics von mir senden wenn der'
                                                                                                ' Kannal ein "nsfw" kannal ist\r\n'
                                                                           + Changeble.syntax + 'hentai -> Ich werde irgendwelche hentai Bilder'
                                                                                                ' schkicken\r\n```'
                                                               , color=Changeble.help_colour), delete_after=15)
                return
            if args[1] == 'pic':
                async with message.channel.typing():
                    await asyncio.sleep(2)
                await message.channel.send(embed=discord.Embed(title='Der "pic" befehl',
                                                               description='```\r\n' +
                                                                           Changeble.syntax + 'pic [Danbooru_tag]\r\n '
                                                                                              '\r\n'
                                                                                              'Bsp.:\r\n'
                                                                                              '\r\n'
                                                                           + Changeble.syntax + 'pic shuvi (no game no life) -> '
                                                                                                'Ich werde Bilder von mir senden\r\n'
                                                                           + Changeble.syntax + 'pic -> Ich werde irgendwelche Bilder'
                                                                                                ' schkicken\r\n```'
                                                               , color=Changeble.help_colour), delete_after=15)
                return
            if args[1] == 'ping':
                async with message.channel.typing():
                    await asyncio.sleep(2)
                await message.channel.send(embed=discord.Embed(title='Der "ping" befehl',
                                                               description='```\r\n' +
                                                                           Changeble.syntax + 'ping\r\n '
                                                                                              '\r\n'
                                                                                              'Bsp.:\r\n'
                                                                                              '\r\n'
                                                                           + Changeble.syntax + 'ping -> Ich werde den'
                                                                                                ' ping von mir senden\r\n ```'
                                                               , color=Changeble.help_colour), delete_after=15)
                return
            if args[1] == 'invite':
                async with message.channel.typing():
                    await asyncio.sleep(2)
                await message.channel.send(embed=discord.Embed(title='Der "invite" befehl',
                                                               description='```\r\n' +
                                                                           Changeble.syntax + 'invite\r\n '
                                                                                              '\r\n'
                                                                                              'Bsp.:\r\n'
                                                                                              '\r\n'
                                                                           + Changeble.syntax + 'invite -> Ich werde den'
                                                                                                ' Einladungslink von mir senden\r\n ```'
                                                               , color=Changeble.help_colour), delete_after=15)
                return
            if args[1] == 'createinvite':
                async with message.channel.typing():
                    await asyncio.sleep(2)
                await message.channel.send(embed=discord.Embed(title='Der "CreateInvite" befehl',
                                                               description='```\r\n' +
                                                                           Changeble.syntax + 'CreateInvite\r\n '
                                                                                              '\r\n'
                                                                                              'Bsp.:\r\n'
                                                                                              '\r\n'
                                                                           + Changeble.syntax + 'CreateInvite -> Ich werde einen'
                                                                                                ' Einladungslink für diesen server'
                                                                                                ' generiren und senden\r\n ```'
                                                               , color=Changeble.help_colour), delete_after=20)
                return
            if args[1] == 'play':
                async with message.channel.typing():
                    await asyncio.sleep(2)
                await message.channel.send(embed=discord.Embed(title='Der "play" befehl',
                                                               description='```\r\n' +
                                                                           Changeble.syntax + 'play [VC] [link]\r\n'
                                                                                              '\r\n'
                                                                                              'VC = Name/ID oder der in dem du'
                                                                                              ' schon bist wenn nix gegeben\r\n'
                                                                                              'link = Noch nicht unsterstützt\r\n'
                                                                                              '\r\n'
                                                                                              'Bsp.:\r\n'
                                                                                              '\r\n'
                                                                           + Changeble.syntax + 'play https://www.youtube.com/watch?v=ts8HxJMAUAY -> Ich werde das lied'
                                                                                                ' Mili - world.execute(me);『German Ver.』_ Jinja'
                                                                                                ' in dem VC wo du bist abspielen\r\n'
                                                                                                '||links sind momentan nicht verfügbar aber ein paar random lieder '
                                                                                                f'({len(os.listdir("Musik/"))}) standert momentan eingetragen also einfach nur {Changeble.syntax}play [channel]||\r\n```'
                                                               , color=Changeble.help_colour), delete_after=20)
                return
            if args[1] == 'stop':
                async with message.channel.typing():
                    await asyncio.sleep(2)
                await message.channel.send(embed=discord.Embed(title='Der "stop" befehl',
                                                               description='```\r\n' +
                                                                           Changeble.syntax + 'stop\r\n'
                                                                                              '\r\n'
                                                                                              'Abhänigkeiten:\r\n'
                                                                                              '\r\n'
                                                                                              '> Du must im selben VC sein wie ich'
                                                                                              '> Ich muss ein Lied spielen\r\n'
                                                                                              '\r\n'
                                                                                              'Bsp.:\r\n'
                                                                                              '\r\n'
                                                                           + Changeble.syntax + 'stop -> Ich werde das lied'
                                                                                                ' was ich momentan spiele abbrechen\r\n```'
                                                               , color=Changeble.help_colour), delete_after=20)
                return
            if args[1] == 'resume':
                async with message.channel.typing():
                    await asyncio.sleep(2)
                await message.channel.send(embed=discord.Embed(title='Der "resume" befehl',
                                                               description='```\r\n' +
                                                                           Changeble.syntax + 'resume\r\n'
                                                                                              '\r\n'
                                                                                              'Abhänigkeiten:\r\n'
                                                                                              '\r\n'
                                                                                              '> Du must im selben VC sein wie ich'
                                                                                              '> Ich muss ein Lied pausirt haben'
                                                                                              '\r\n'
                                                                                              'Bsp.:\r\n'
                                                                                              '\r\n'
                                                                           + Changeble.syntax + 'resume -> Ich werde das lied'
                                                                                                ' was ich momentan pausirt habe wieder starten\r\n```'
                                                               , color=Changeble.help_colour), delete_after=20)
                return
            if args[1] == 'pause':
                async with message.channel.typing():
                    await asyncio.sleep(2)
                await message.channel.send(embed=discord.Embed(title='Der "pause" befehl',
                                                               description='```\r\n' +
                                                                           Changeble.syntax + 'pause\r\n'
                                                                                              '\r\n'
                                                                                              'Abhänigkeiten:\r\n'
                                                                                              '\r\n'
                                                                                              '> Du must im selben VC sein wie ich\r\n'
                                                                                              '> Ich muss ein Lied spielen\r\n'
                                                                                              '\r\n'
                                                                                              'Bsp.:\r\n'
                                                                                              '\r\n'
                                                                           + Changeble.syntax + 'pause -> Ich werde das Lied'
                                                                                                ' was ich momentan spiele pausiren\r\n```'
                                                               , color=Changeble.help_colour), delete_after=20)
                return
            else:
                async with message.channel.typing():
                    await asyncio.sleep(2)
                await message.channel.send(embed=discord.Embed(description='Es tut mir leid, aber anscheinend '
                                                                           'ist das kein Befehl für mich',
                                                               colour=Changeble.error_color), delete_after=20)
                message.content = ''
                await help(message)
        return
    except discord.errors.Forbidden:
        await message.guild.leave()
        return
