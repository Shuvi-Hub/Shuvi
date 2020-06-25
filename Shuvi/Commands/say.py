import asyncio

import discord

import Changeble


async def say(message):
    try:
        args = message.content.split(' ', 1)
        if len(args) == 2:
            mess = args[1]
            async with message.channel.typing():
                await asyncio.sleep(2)
            await message.channel.send(mess)
        else:
            async with message.channel.typing():
                await asyncio.sleep(2)
            embed = discord.Embed(description='Du hast mir nicht gesagt was ich sagen soll!', colour=Changeble.error_color)
            await message.channel.send(embed=embed)
    except discord.Forbidden:
        await message.guild.leave()
