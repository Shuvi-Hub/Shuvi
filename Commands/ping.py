import asyncio

import discord

import Changeble


async def ping(message, client):
    ping_ = round(client.latency * 1000)
    async with message.channel.typing():
        await asyncio.sleep(2)
    message = await message.channel.send(embed=discord.Embed(description=f'Mein ping is {ping_}ms',
                                                             colour=Changeble.apply_color))
    await asyncio.sleep(2)
    await message.delete()
