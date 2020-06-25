import asyncio
import random

import discord
import os
import Changeble



async def play(message, client):
    try:
        musik = random.choice(os.listdir('Musik/'))
        c = None
        wo = message.content.split(' ')
        if len(wo) >= 2:
            if wo[1].startswith('http'):
                c = discord.utils.find(lambda m: str(message.author.voice.channel.id) in str(m.id),
                                       message.guild.voice_channels)
                url = wo[1:]
            else:
                if len(wo) == 3 and wo[2].startswith('http'):
                    pass
                else:
                    c = discord.utils.find(lambda m: wo[1] in str(m.name), message.guild.voice_channels)
        elif message.author.voice:
            c = discord.utils.find(lambda m: str(message.author.voice.channel.id) in str(m.id),
                                   message.guild.voice_channels)
        if c is not None:
            if not message.guild.voice_client:
                vc = await c.connect()
                async with message.channel.typing():
                    await asyncio.sleep(1)
                await message.channel.send(embed=discord.Embed(description=f'bin mit {c} verbunden'), delete_after=5)
            else:
                vc = message.guild.voice_client
                await vc.move_to(c)
            vc.play(discord.FFmpegPCMAudio('Musik/' + musik))
            while vc.is_playing() or vc.is_paused(): #and not MUTED????
                await asyncio.sleep(2)
            await vc.disconnect()
    except discord.errors.Forbidden:
        try:
            await message.channel.send(embed=discord.Embed(description='Mir wurden leider die rechte von '
                                                                       f'{message.guild.owner.mention}'
                                                                       ' vorenthalten', colour=Changeble.error_color)
                                       , delete_after=5)
        except discord.errors.Forbidden:
            await message.guild.leaf()


async def stop(message):
    if message.guild.voice_client is not None:
        if message.author.voice is not None:
            if message.author.voice.channel.id == message.guild.voice_client.channel.id:
                message.guild.voice_client.stop()
                async with message.channel.typing():
                    await asyncio.sleep(1)
                await message.channel.send(
                    embed=discord.Embed(description='Habe es beendet!', colour=Changeble.apply_color), delete_after=3)
            else:
                async with message.channel.typing():
                    await asyncio.sleep(1)
                await message.channel.send(
                    embed=discord.Embed(description='Du bist nicht mit im VC, du hast mir nix zu sagen!',
                                        colour=Changeble.error_color), delete_after=3)
        else:
            async with message.channel.typing():
                await asyncio.sleep(1)
            await message.channel.send(
                embed=discord.Embed(description='Du bist nicht mal in irgendeinem VC, du hast mir nix zu sagen!',
                                      colour=Changeble.error_color), delete_after=3)
async def pause(message):
    if message.guild.voice_client is not None and message.guild.voice_client.is_playing():
        message.guild.voice_client.pause()
        async with message.channel.typing():
            await asyncio.sleep(1)
        await message.channel.send(embed=discord.Embed(description=f'ich habe das lied in {message.guild.voice_client.channel} pausiert'), delete_after=5)
async def resume(message):
    if message.guild.voice_client is not None and not message.guild.voice_client.is_playing():
        message.guild.voice_client.resume()
        async with message.channel.typing():
            await asyncio.sleep(1)
        await message.channel.send(embed=discord.Embed(description=f'Ich habe wieder die Musik in {message.guild.voice_client.channel} gestartet'), delete_after=5)
