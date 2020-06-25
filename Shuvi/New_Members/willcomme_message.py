import discord
from discord import Guild

from Changeble import autoroles
from New_Members import auto_role


async def willkommens_message(member):
    guild: Guild = member.guild
    if not member.bot:
        embed = discord.Embed(description=f'Herzlich willkommen auf {guild.name}, {member.mention}', colour=0xd13d3d)
        try:
            if not member.dm_channel:
                await member.create_dm()
            await member.dm_channel.send(embed=embed)
        except discord.errors.Forbidden:
            print(f'Ich konnte {member.name} auf dem Server {guild.name} keine Willkommens naricht senden')
        await auto_role.giveAutorole(member)
        #autoguild: int = autoroles.get(guild.id)
        #if autoguild and autoguild['memberrollen']:
            #for roleId in autoguild['memberrollen']:
                #role = guild.get_role(roleId)
                #if role:
                    #await member.add_roles(role, reason='AutoRoles', atomic=True)
                    #return
    #else:
        #autoguild = autoroles.get(guild.id)
        #if autoguild and autoguild['botrollen']:
            #for roleId in autoguild['botrollen']:
                #role = guild.get_role(roleId)
                #if role:
                    #await member.add_roles(role, reason='AutoRoles', atomic=True)
                    #return
