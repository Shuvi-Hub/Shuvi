import discord
import asyncio

import Changeble


async def help(message, client=None):
    message.content = message.content.lower()
    args = message.content.split(' ')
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
            embed.add_field(name='Fun', value=Changeble.syntax + 'say [Text den ich sagen soll]\r\n'
                                              + Changeble.syntax + '8ball [Frage]\r\n'
                                              + Changeble.syntax + 'hentai [Danbooru_tag]\r\n'
                                              + Changeble.syntax + 'pic [Danbooru_tag]', inline=False)
            embed.add_field(name='Infos', value=Changeble.syntax + 'help [command]\r\n'
                                                + Changeble.syntax + 'userinfo [user/ID]\r\n'
                                                + Changeble.syntax + 'invite', inline=False)
            embed.set_footer(text=Changeble.syntax + 'help [command] für genauere Infos')
            message = await message.channel.send(embed=embed)
        await asyncio.sleep(30)
        await message.delete()
    else:
        if args[1] == 'clear':
            async with message.channel.typing():
                await asyncio.sleep(2)
            clear = await message.channel.send(embed=discord.Embed(title='Der "clear" befehl',
                                                                   description='```\r\n' +
                                                                               Changeble.syntax + 'clear [anzahl] oder "all"\r\n'
                                                                                                  '\r\n'
                                                                                                  'Bsp.:\r\n'
                                                                                                  '\r\n'
                                                                               + Changeble.syntax + 'clear 3 -> Löscht nur 3 unangepinnte Narichten\r\n'
                                                                                                    '\r\n'
                                                                   , color=Changeble.help_colour))
            await asyncio.sleep(20)
            await clear.delete()
            return
        if args[1] == 'kick':
            async with message.channel.typing():
                await asyncio.sleep(2)
            kick = await message.channel.send(embed=discord.Embed(title='Der "kick" befehl',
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
                                                                                                   ' -> wird auch mich devinitiv kicken```'
                                                                  , color=Changeble.help_colour))
            await asyncio.sleep(20)
            await kick.delete()
            return
        if args[1] == 'ban':
            async with message.channel.typing():
                await asyncio.sleep(2)
            ban = await message.channel.send(embed=discord.Embed(title='Der "ban" befehl',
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
                                                                                                  ' -> wird auch mich devinitiv banen```'
                                                                 , color=Changeble.help_colour))
            await asyncio.sleep(20)
            await ban.delete()
            return
        if args[1] == 'unban':
            async with message.channel.typing():
                await asyncio.sleep(2)
            unban = await message.channel.send(embed=discord.Embed(title='Der "unban" befehl',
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
                                                                                                    ' -> wird auch mich devinitiv entbanen```'
                                                                   , color=Changeble.help_colour))
            await asyncio.sleep(20)
            await unban.delete()
            return
        if args[1] == 'say':
            async with message.channel.typing():
                await asyncio.sleep(2)
            say = await message.channel.send(embed=discord.Embed(title='Der "say" befehl',
                                                                 description='```\r\n' +
                                                                             Changeble.syntax + 'say [Text den ich sagen soll]\r\n'
                                                                                                '(Ps: wenn zeichen dem '
                                                                                                'Prefix entsprechen '
                                                                                                'dann wird dieser nicht'
                                                                                                ' mit angezeigt...)\r\n'
                                                                                                '\r\n'
                                                                                                'Bsp.:\r\n'
                                                                                                '\r\n'
                                                                             + Changeble.syntax + 'say Hi -> Ich werde Hi sagen'
                                                                 , color=Changeble.help_colour))
            await asyncio.sleep(20)
            await say.delete()
            return
        if args[1] == '8ball':
            async with message.channel.typing():
                await asyncio.sleep(2)
            ball = await message.channel.send(embed=discord.Embed(title='Der "8ball" befehl',
                                                                  description='```\r\n' +
                                                                              Changeble.syntax + '8ball [Frage die ich beandworten soll]\r\n'
                                                                                                 '\r\n'
                                                                                                 'Bsp.:\r\n'
                                                                                                 '\r\n'
                                                                              + Changeble.syntax + '8ball Wird es heute regnen? -> Ich werde das 100%'
                                                                                                   ' vertrauenswürdige Orakel befragen'
                                                                  , color=Changeble.help_colour))
            await asyncio.sleep(20)
            await ball.delete()
            return
        if args[1] == 'help':
            async with message.channel.typing():
                await asyncio.sleep(2)
            hel = await message.channel.send(embed=discord.Embed(title='Der "help" befehl',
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
                                                                                                  ' kennen um hier her zu kommen...```'
                                                                 , color=Changeble.help_colour))
            await asyncio.sleep(20)
            await hel.delete()
            return
        if args[1] == 'userinfo':
            async with message.channel.typing():
                await asyncio.sleep(2)
            userinfo = await message.channel.send(embed=discord.Embed(title='Der "userinfo" befehl',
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
                                                                                                       ' Ich werde Infos über mich preisgeben\r\n'
                                                                      , color=Changeble.help_colour))
            await asyncio.sleep(20)
            await userinfo.delete()
            return
        if args[1] == 'addglobal':
            async with message.channel.typing():
                await asyncio.sleep(2)
            addglobal = message.channel.send(embed=discord.Embed(title='Der "addGlobal" befehl',
                                                                 description='```\r\n' +
                                                                             Changeble.syntax + 'addGlobal\r\n'
                                                                                                '\r\n'
                                                                                                'Bsp.:\r\n'
                                                                                                '\r\n'
                                                                             + Changeble.syntax + 'addGlobal ->'
                                                                                                  ' Ich werde einen Global Chat für'
                                                                                                  ' diesen Kannal erstellen\r\n'
                                                                 , color=Changeble.help_colour))
            await asyncio.sleep(20)
            await addglobal.delete()
            if args[1] == 'removeglobal':
                async with message.channel.typing():
                    await asyncio.sleep(2)
            removeglobal = await message.channel.send(embed=discord.Embed(title='Der "removeGlobal" befehl',
                                                                          description='```\r\n' +
                                                                                      Changeble.syntax + 'removeGlobal\r\n'
                                                                                                         '\r\n'
                                                                                                         'Bsp.:\r\n'
                                                                                                         '\r\n'
                                                                                      + Changeble.syntax + 'removeGlobal ->'
                                                                                                           ' Ich werde den (fals vorhabden) Global Chat für'
                                                                                                           ' diesen Kannal entfernen\r\n'
                                                                          , color=Changeble.help_colour))
            await asyncio.sleep(20)
            await removeglobal.delete()
            return
        if args[1] == 'hentai':
            async with message.channel.typing():
                await asyncio.sleep(2)
            hentai = await message.channel.send(embed=discord.Embed(title='Der "hentai" befehl',
                                                                    description='```\r\n' +
                                                                                Changeble.syntax + 'hentai [Danbooru_tag]\r\n'
                                                                                                   '\r\n'
                                                                                                   'Bsp.:\r\n'
                                                                                                   '\r\n'
                                                                                + Changeble.syntax + 'hentai shuvi (no game no life) ->'
                                                                                                     ' Ich werde hentai pics von mir senden wenn der'
                                                                                                     ' Kannal ein "nsfw" kannal ist\r\n'
                                                                                + Changeble.syntax + 'hentai -> Ich werde irgendwelche hentai Bilder'
                                                                                                     ' schkicken'
                                                                    , color=Changeble.help_colour))
            await asyncio.sleep(15)
            await hentai.delete()
            return
        if message.content.startswith('pic'):
            async with message.channel.typing():
                await asyncio.sleep(2)
            pic = await message.channel.send(embed=discord.Embed(title='Der "pic" befehl',
                                                                 description='```\r\n' +
                                                                             Changeble.syntax + 'pic [Danbooru_tag]\r\n '
                                                                                                '\r\n'
                                                                                                'Bsp.:\r\n'
                                                                                                '\r\n'
                                                                             + Changeble.syntax + 'pic shuvi (no game no life) -> '
                                                                                                  'Ich werde Bilder von mir senden\r\n'
                                                                             + Changeble.syntax + 'pic -> Ich werde irgendwelche Bilder'
                                                                                                  ' schkicken'
                                                                 , color=Changeble.help_colour))
            await asyncio.sleep(15)
            await pic.delete()
            return
        if message.content.startswith('ping'):
            async with message.channel.typing():
                await asyncio.sleep(2)
            ping = await message.channel.send(embed=discord.Embed(title='Der "ping" befehl',
                                                                  description='```\r\n' +
                                                                              Changeble.syntax + 'ping\r\n '
                                                                                                 '\r\n'
                                                                                                 'Bsp.:\r\n'
                                                                                                 '\r\n'
                                                                              + Changeble.syntax + 'ping -> Ich werde den'
                                                                                                   ' ping von mir senden\r\n '
                                                                  , color=Changeble.help_colour))
            await asyncio.sleep(15)
            await ping.delete()
            return
        if message.content.startswith('invite'):
            async with message.channel.typing():
                await asyncio.sleep(2)
            ping = await message.channel.send(embed=discord.Embed(title='Der "invite" befehl',
                                                                  description='```\r\n' +
                                                                              Changeble.syntax + 'invite\r\n '
                                                                                                 '\r\n'
                                                                                                 'Bsp.:\r\n'
                                                                                                 '\r\n'
                                                                              + Changeble.syntax + 'invite -> Ich werde den'
                                                                                                   ' Einladungslink von mir senden\r\n '
                                                                  , color=Changeble.help_colour))
            await asyncio.sleep(15)
            await ping.delete()
            return
        if message.content.startswith('createinvite'):
            async with message.channel.typing():
                await asyncio.sleep(2)
            ping = await message.channel.send(embed=discord.Embed(title='Der "createInvite" befehl',
                                                                  description='```\r\n' +
                                                                              Changeble.syntax + 'createInvite\r\n '
                                                                                                 '\r\n'
                                                                                                 'Bsp.:\r\n'
                                                                                                 '\r\n'
                                                                              + Changeble.syntax + 'createInvite -> Ich werde einen'
                                                                                                   ' Einladungslink für diesen server'
                                                                                                   ' generiren und senden\r\n '
                                                                  , color=Changeble.help_colour))
            await asyncio.sleep(15)
            await ping.delete()
            return
        else:
            async with message.channel.typing():
                await asyncio.sleep(2)
            message = await message.channel.send(embed=discord.Embed(description='Es tut mir leid, aber anscheinend '
                                                                                 'ist das kein Befehl für mich',
                                                                     colour=Changeble.error_color))
            await asyncio.sleep(3)
            await message.delete()
            message.content = ''
            await help(message)
