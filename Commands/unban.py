import asyncio

import discord
from discord import User

import Changeble


async def unban(message, root):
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
                try:
                    await message.guild.unban(user)
                except discord.Forbidden:
                    async with message.channel.typing():
                        await asyncio.sleep(1)
                    await message.channel.send(embed=discord.Embed(description='Upsi... ich glaube ich habe keine rechte '
                                                                            'vom Owner erhalten',
                                                                    color=Changeble.error_color))
                    return
                async with message.channel.typing():
                    await asyncio.sleep(2)
                message = await message.channel.send(f'Ich habe denn ban von {user} aufgehoben')
                await asyncio.sleep(2)
                await message.delete()
        else:
            async with message.channel.typing():
                await asyncio.sleep(2)
            embed = discord.Embed(description='Du hast mir nicht gesagt wen ich entbanen soll!',
                                  colour=Changeble.error_color)
            message = await message.channel.send(embed=embed)
            await asyncio.sleep(2)
            await message.delete()
