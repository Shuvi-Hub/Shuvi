import asyncio
import json
import os

import discord
from discord import Guild

import Changeble

if os.path.isfile("autoroles.json"):
    with open('autoroles.json', encoding='utf-8') as f:
        autorole = json.load(f)
else:
    autorole = {"autoroles": []}
    with open('autoroles.json', 'w') as f:
        json.dump(autorole, f, indent=4)


async def addAutorole(message, root):
    if message.author.guild_permissions.administrator or root is True:
        if not guild_exists(message.guild.id):
            args = message.content.split(' ')
            if len(args) > 0:
                rolename = args.__str__()[1:-1].replace("'", '').replace(", ", ' ').replace('<@', '').replace('>', '') \
                    .replace('&', '').replace('addAutorole ', '')
                print(rolename)
                if rolename.isdigit():
                    rolle = discord.utils.find(lambda m: rolename in str(m.id), message.guild.roles)
                else:
                    rolle = discord.utils.find(lambda m: rolename in m.name, message.guild.roles)
                if rolle is None:
                    embed = discord.Embed(description=f'Ich konnte keine Rolle mit diesem/r Namen/ID {rolename} finden'
                                          , colour=Changeble.error_color)
                    message = await message.channel.send(embed=embed)
                    await asyncio.sleep(3)
                    await message.delete()
                else:
                    new_autorole = {
                        "guildId": message.guild.id,
                        "role": rolle.id,
                        "invite": f'{(await message.channel.create_invite()).url}'
                    }
                    autorole["autoroles"].append(new_autorole)
                    with open('autoroles.json', 'w') as ff:
                        json.dump(autorole, ff, indent=4)
                    await message.channel.send(f'Ich habe die Autorole {rolle} gespeichert.')
        else:
            args = message.content.split(' ')
            if len(args) > 0:
                rolename = args.__str__()[1:-1].replace("'", '').replace(", ", ' ').replace('<@', '').replace('>', '') \
                    .replace('&', '').replace('addAutorole ', '')
                print(rolename)
                if rolename.isdigit():
                    rolle = discord.utils.find(lambda m: rolename in str(m.id), message.guild.roles)
                else:
                    rolle = discord.utils.find(lambda m: rolename in m.name, message.guild.roles)
                if rolle is None:
                    embed = discord.Embed(description=f'Ich konnte keine Rolle mit diesem/r Namen/ID {rolename} finden'
                                          , colour=Changeble.error_color)
                    message = await message.channel.send(embed=embed)
                    await asyncio.sleep(3)
                    await message.delete()
                else:
                    guild_id = autorole['autoroles']
                    member_roles = int(guild_id['role'])
                    member_roles.append(rolle.id)
                    guild_id.update({'role': member_roles})
                    autorole.update({message.guild.id: guild_id})

                    with open('autoroles.json', 'w') as file:
                        json.dump(autorole, file, indent=4)


async def removeAutorole(message, root):
    if message.author.guild_permissions.administrator or root is True:
        if guild_exists(message.guild.id):
            args = message.content.split(' ')
            rolename = args.__str__()[1:-1].replace("'", '').replace(", ", ' ').replace('<@', '').replace('>', '') \
                .replace('&', '').replace('removeAutorole ', '')
            if rolename.isdigit():
                rolle = discord.utils.find(lambda m: rolename in str(m.id), message.guild.roles)
            else:
                rolle = discord.utils.find(lambda m: rolename in m.name, message.guild.roles)
            role = get_role_id(rolle)
            autorole["autoroles"].pop(role)
            with open('autoroles.json', 'w') as ff:
                json.dump(autorole, ff, indent=4)
            await message.channel.send(f'Ich habe die Autorole {rolle} entfernt.')


async def giveAutorole(member):
    guild: Guild = member.guild
    if not member.bot:
        autoguild: int = autorole.get(guild.id)
        if autoguild and autoguild['memberrollen']:
            for roleId in autoguild['memberrollen']:
                role = guild.get_role(roleId)
                if role:
                    await member.add_roles(role, reason='AutoRoles', atomic=True)
                    return
    else:
        autoguild = autorole.get(guild.id)
        if autoguild and autoguild['botrollen']:
            for roleId in autoguild['botrollen']:
                role = guild.get_role(roleId)
                if role:
                    await member.add_roles(role, reason='AutoRoles', atomic=True)
                    return


def guild_exists(guildId):
    for autoroles in autorole['autoroles']:
        if int(autoroles['guildId'] == int(guildId)):
            return True
    return False


def get_rolle(guild_id, roleId=None):
    rolle = None
    for role in autorole["autoroles"]:
        if int(role['guildId'] == int(guild_id)):
            if roleId:
                if int(role["role_id"]) == int(roleId):
                    rolle = role
            else:
                rolle = role
    return rolle


def get_role_id(rolle):
    role = -1
    i = 0
    for autoroles in autorole["autoroles"]:
        if autoroles["role"] == rolle:
            role = i
        i += 1
    return role
