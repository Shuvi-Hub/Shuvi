import asyncio

import discord

import Changeble


def is_not_pinned(message):
    return not message.pinned


async def clear(message, root):
    try:
        if message.author.permissions_in(message.channel).manage_messages or root is True:
            args = message.content.replace('clear', '').replace(' ', '').split(' ')
            if not args == ['']:
                if args[0] == 'all':
                    await message.channel.purge(limit=999999999999999999999999999999999999999999999999999999999999999999999,
                                                check=is_not_pinned)
                    async with message.channel.typing():
                        await asyncio.sleep(2)
                    await message.channel.send(embed=discord.Embed(description='Ich habe alle unangepinnten '
                                                                               'Narichhten gelöcht.'
                                                                   , colour=Changeble.apply_color), delete_after=3)
                    return
                if args[0].isdigit():
                    count = int(args[0])
                    deleted = await message.channel.purge(limit=count, check=is_not_pinned)
                    if len(deleted) > 1:
                        async with message.channel.typing():
                            await asyncio.sleep(2)
                        await message.channel.send(embed=discord.Embed(description=f'Ich habe {len(deleted)}'
                                                                                       ' unangepinnte Narichhten'
                                                                                       ' gelöcht.'
                                                                           , colour=Changeble.apply_color), delete_after=3)
                        return
                    if len(deleted) == 1:
                        async with message.channel.typing():
                            await asyncio.sleep(2)
                        await message.channel.send(embed=discord.Embed(description='Ich habe 1 unangepinnte'
                                                                                       ' Narichht gelöcht.'
                                                                           , colour=Changeble.apply_color), delete_after=3)
                        return
                    else:
                        async with message.channel.typing():
                            await asyncio.sleep(2)
                        await message.channel.send(embed=discord.Embed(description='Ich konnte leider keien '
                                                                                       'Narichten löschen, weil keine'
                                                                                       ' unangepinnten Narichten da '
                                                                                       'sind.'
                                                                           , colour=Changeble.error_color), delete_after=3)
                    deleted = await message.channel.purge(check=is_not_pinned)
                    if len(deleted) > 1:
                        async with message.channel.typing():
                            await asyncio.sleep(2)
                        await message.channel.send(embed=discord.Embed(description=f'Ich habe {len(deleted)} '
                                                                                   'unangepinnte Narichhten'
                                                                                   ' gelöcht.'
                                                                       , colour=Changeble.apply_color), delete_after=3)
                    return
            else:
                async with message.channel.typing():
                    await asyncio.sleep(2)
                await message.channel.send(embed=discord.Embed(description='Du hast mir nicht gesagt wie viele'
                                                                           ' Narichten ich löschen soll,'
                                                                           f' {message.author.mention} ich werde '
                                                                           'nur die momentan geladen und'
                                                                           ' unangepinnten Nachrichten!',
                                                               colour=Changeble.error_color), delete_after=3)
                deleted = await message.channel.purge(check=is_not_pinned)
                if len(deleted) > 1:
                    async with message.channel.typing():
                        await asyncio.sleep(2)
                    await message.channel.send(embed=discord.Embed(description=f'Ich habe {len(deleted)}'
                                                                               ' unangepinnte Narichhten gelöcht.'
                                                                   , colour=Changeble.apply_color), delete_after=3)
                    return
                if len(deleted) == 1:
                    async with message.channel.typing():
                        await asyncio.sleep(2)
                    await message.channel.send(embed=discord.Embed(description='Ich habe 1 unangepinnte'
                                                                               ' Narichht gelöcht.'
                                                                   , colour=Changeble.apply_color), delete_after=3)
                    return
                else:
                    await message.channel.send(embed=discord.Embed(description='Ich konnte leider keien Narichten'
                                                                               ' löschen, weil keine unangepinnten '
                                                                               'Narichten da sind.'
                                                                   , colour=Changeble.error_color), delete_after=3)
        else:
            async with message.channel.typing():
                await asyncio.sleep(2)
            await message.channel.send(embed=discord.Embed(description=f'Upsi... Ich glaube du darfst das '
                                                                       f'gernicht, {message.author.mention}',
                                                           colour=Changeble.error_color), delete_after=3)
    except discord.errors.Forbidden:
        await message.guild.leave()
        return
