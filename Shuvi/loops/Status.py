import asyncio

import discord

import Changeble


async def status(client):
    while True:
        await client.change_presence(activity=discord.Game(Changeble.syntax + 'help ║ Test build'),
                                     status=discord.Status.online)
        await asyncio.sleep(10000)
