import asyncio

import discord
from discord import User

import Changeble


async def unban(message, root):
    try:
        if message.author.guild_permissions.ban_members or root is True:
            args = message.content.split(' ')
            if len(args) == 2:
                if args[1].isdigit():
                    user: User = discord.utils.find(lambda banentry: args[1] in str(banentry.user.id),
                                                    await message.guild.bans()).user
                else:
                    user: User = discord.utils.find(lambda banentry: args[1] in banentry.user.name,
                                                    await message.guild.bans()).user
                if user:
                    await message.guild.unban(user)
                    async with message.channel.typing():
                        await asyncio.sleep(2)
                    await message.channel.send(discord.Embed(description=f'Ich habe denn ban von {user} aufgehoben'
                                                             , colour=Changeble.apply_color), delete_after=3)
            else:
                async with message.channel.typing():
                    await asyncio.sleep(2)
                await message.channel.send(embed=discord.Embed(description='Du hast mir nicht gesagt wen ich entbanen soll!',
                                           colour=Changeble.error_color), delete_after=3)
    except discord.errors.Forbidden:
        try:
            await message.channel.send(embed=discord.Embed(description='Mir wurden leider die rechte von '
                                                                       f'{message.guild.owner.mention}'
                                                                       ' vorenthalten', colour=Changeble.error_color)
                                       , delete_after=5)
        except discord.errors.Forbidden:
            await message.guild.leaf()
