import asyncio
import random

from discord import Guild

import Changeble


async def rainbow_role(client):
    while True:
        guild: Guild = client.get_guild(Changeble.guildId)
        if guild:
            role = guild.get_role(Changeble.rainbow_rolle)
            if role:
                if role.position < guild.get_member(client.user.id).top_role.position:
                    await role.edit(colour=random.choice(Changeble.colours))
                    await asyncio.sleep(10)
