import asyncio

import discord

import Changeble


async def ping(message, client):
    try:
        ping_ = round(client.latency * 1000)
        async with message.channel.typing():
            await asyncio.sleep(2)
        await message.channel.send(embed=discord.Embed(description=f'Mein ping is {ping_}ms',
                                                       colour=Changeble.apply_color)
                                   , delete_after=4)
    except discord.errors.Forbidden:
        try:
            await message.channel.send(embed=discord.Embed(description='Mir wurden leider die rechte von '
                                                                       f'{message.guild.owner.mention}'
                                                                       ' vorenthalten', colour=Changeble.error_color)
                                       , delete_after=5)
        except discord.errors.Forbidden:
            await message.guild.leaf()
