import asyncio

import discord

import Changeble


async def invite(message):
    async with message.channel.typing():
        await asyncio.sleep(2)
        try:
            await message.channel.send(embed=discord.Embed(description=f'ECHT?!?! {message.author.mention} du willst mich auf '
                                                                     f'deinem server einladen?\r\n'
                                                                     f'ich freu mich ja schon ^^. Hier bitte '
                                                                     f'[Lade mich ein]({Changeble.invite})',
                                                            color=Changeble.invite_color))
        except discord.errors.Forbidden:
            await message.guild.leave()
            return

