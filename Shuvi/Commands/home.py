import asyncio

import discord
from discord import Guild

import Changeble


async def home(message, client):
    guild: Guild = discord.utils.find(lambda m: str(Changeble.guildId) in str(m.id), client.guilds)
    for TextChannel in guild.text_channels:
        if str(TextChannel) != '':
            invite = TextChannel
            break
    home = await invite.create_invite(max_age=900, max_uses=1, reason='Jemand will dem Server beiterten')
    async with message.channel.typing():
        await asyncio.sleep(2)
    try:
        await message.channel.send(
            embed=discord.Embed(description=f'ECHT?!?! {message.author.mention} du willst zu mir nach'
                                            f' Hause kommen?\r\n'
                                            f'ich freu mich ja schon ^^. Hier bitte '
                                            f'[Ich lade dich ein]({home})',
                                color=Changeble.invite_color))
    except discord.errors.Forbidden:
        await message.guild.leave()
        return
