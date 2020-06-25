import asyncio
import json

import aiohttp
import discord

import Changeble


async def search_danbooru(message):
    hentai: str = ''
    tags = message.content.lower().split(' ')[1:]
    search = ' '.join(tags).replace(' ', '_')
    if not tags:
        tags = 'Random'
    async with message.channel.typing():
        if message.channel.is_nsfw():
            url = 'https://danbooru.donmai.us'
            data_arg = {
                'tags': search + ' -rating:safe',
                'random': True
            }
        else:
            url = 'https://safebooru.donmai.us'
            data_arg = {
                'tags': search,
                'random': True
            }

        danbooru_auth = aiohttp.BasicAuth(login=Changeble.hentai_user, password=Changeble.hentai_apikey)
        async with aiohttp.ClientSession(auth=danbooru_auth) as session:
            async with session.get(url + '/posts.json', data=json.dumps(data_arg),
                                   headers={'Content-Type': 'application/json'}) as response:
                if response.status != 200:
                    async with message.channel.typing():
                        await asyncio.sleep(2)
                    message = await message.channel.send(embed=discord.Embed(description=f'Ich konnte keine verbindung '
                                                                                         f'zu {url} aufbauen\r\n'
                                                                                         f'[Network status '
                                                                                         f'{response.status}]:'
                                                                                         f' {response.reason}',
                                                                             colour=Changeble.error_color))
                    await asyncio.sleep(4)
                    await message.delete()
                    return False
                posts = await response.json(content_type=None)
    if not posts:
        async with message.channel.typing():
            await asyncio.sleep(1.25)
        message = await message.channel.send(embed=discord.Embed(description='Sorry... Nix da TwT',
                                                                 colour=Changeble.error_color))
        await asyncio.sleep(2)
        await message.delete()
    for post in posts[:4]:
        hentai += 'https://danbooru.donmai.us/posts/' + str(post['id']) + '\r\n'
    if hentai != '':
        try:
            await message.channel.send(f'Bitteschön {message.author.mention}. Das sind ein paar pics die ich für:'
                                       f' `{" ".join(tags)}` gefunden habe\r\n' + hentai)
        except discord.errors.Forbidden:
            await message.guild.leave()
