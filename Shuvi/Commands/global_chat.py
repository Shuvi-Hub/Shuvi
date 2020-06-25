import asyncio
import json
import os
import discord
from discord import Guild, TextChannel

import Changeble

if os.path.isfile("JSON/servers.json"):
    with open('JSON/servers.json', encoding='utf-8') as f:
        servers = json.load(f)
else:
    servers = {"servers": []}
    if not os.path.isdir('JSON/'):
        os.makedirs('JSON/')
    with open('JSON/servers.json', 'w') as f:
        json.dump(servers, f, indent=4)


async def addGlobal(message, root):
    if message.author.guild_permissions.administrator or root is True:
        if not guild_exists(message.guild.id):
            server = {
                "guildId": message.guild.id,
                "channelId": message.channel.id,
                "invite": f'{(await message.channel.create_invite()).url}'
            }
            servers["servers"].append(server)
            with open('JSON/servers.json', 'w') as ff:
                json.dump(servers, ff, indent=4)
                async with message.channel.typing():
                    await asyncio.sleep(2)
            embed = discord.Embed(description=f'Ich habe den Global Chat für {message.channel.name} hinzugefügt\r\n'
                                              '!!!ACHTUNG!!!\r\n'
                                              'Du wirst mit fremden Personen reden',
                                  colour=Changeble.apply_color)
            message = await message.channel.send(embed=embed)
            await asyncio.sleep(5)
            await message.delete()
        else:
            async with message.channel.typing():
                await asyncio.sleep(2)
            embed = discord.Embed(description=f'Dieser Server ({message.channel.name}) hat bereits einen Global Chat',
                                  colour=Changeble.apply_color)
            message = await message.channel.send(embed=embed)
            await asyncio.sleep(2)
            await message.delete()
    else:
        async with message.channel.typing():
            await asyncio.sleep(2)
        await message.channel.send(embed=discord.Embed(description='Upsi... Ich glaube du darfst das gernicht,'
                                                                   f' {message.author.name}', colour=Changeble.error_color)
                                   , delete_after=3)
        await asyncio.sleep(2)
        await message.delete()


async def removeGlobal(message, root):
    if message.author.guild_permissions.administrator or root is True:
        if guild_exists(message.guild.id):
            globalId = get_globalChat_id(message.guild.id)
            if globalId != -1:
                servers["servers"].pop(globalId)
                with open('JSON/servers.json', 'w') as ff:
                    json.dump(servers, ff, indent=4)
            async with message.channel.typing():
                await asyncio.sleep(2)
            await message.channel.send(embed=discord.Embed(description=f'Ich habe den Global Chat für {message.channel.name} entfernt',
                                                           colour=Changeble.apply_color), delete_after=3)
    else:
        async with message.channel.typing():
            await asyncio.sleep(2)
        await message.channel.send(embed=discord.Embed(description=f'Upsi... Ich glaube du darfst das gernicht,'
                                                                   f' {message.author.name}',
                                                       colour=Changeble.error_color), delete_after=3)


async def sendAll(message, client):
    await message.delete()
    embed = discord.Embed(description=message.content, colour=Changeble.global_color)
    embed.set_author(name=message.author.name, icon_url=message.author.avatar_url)
    embed.set_footer(text=f'Gesendet von {message.author} auf {message.guild.name}')
    for server in servers["servers"]:
        guild: Guild = client.get_guild(int(server["guildId"]))
        if guild:
            channel: TextChannel = guild.get_channel(int(server["channelId"]))
            if channel:
                async with channel.typing():
                    await asyncio.sleep(0.25)
                try:
                    await channel.send(embed=embed)
                except discord.errors.Forbidden:
                    await message.guild.leave()
                    return
            else:
                servers["servers"].pop(message.channel.id)
        else:
            servers["servers"].pop(message.guild.id)


def guild_exists(guildId):
    for server in servers['servers']:
        if int(server["guildId"] == int(guildId)):
            return True
    return False


def get_globalChat(guild_id, channelId=None):
    globalChat = None
    for server in servers["servers"]:
        if int(server["guildId"]) == int(guild_id):
            if channelId:
                if int(server["channelId"]) == int(channelId):
                    globalChat = server
            else:
                globalChat = server
    return globalChat


def get_globalChat_id(guild_id):
    globalChat = -1
    i = 0
    for server in servers["servers"]:
        if int(server["guildId"]) == int(guild_id):
            globalChat = i
        i += 1
    return globalChat
