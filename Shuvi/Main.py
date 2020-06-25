from discord.ext import commands

import Changeble
import Command_Manager
from Commands.global_chat import get_globalChat, sendAll
from New_Members import willcomme_message
from loops import Status, rainbow_role

client = commands.Bot(command_prefix=Changeble.syntax)


@client.event
async def on_ready():
    client.loop.create_task(Status.status(client))
    client.loop.create_task(rainbow_role.rainbow_role(client))
    print(f'Ich bin als {client.user.name} eingelogt')


@client.event
async def on_member_join(member):
    await willcomme_message.willkommens_message(member)


# await auto_role.giveAutorole(member)

@client.event
async def on_message(message):
    if message.author.bot:
        return
    elif not message.content.startswith(Changeble.syntax):
        if get_globalChat(message.guild.id, message.channel.id):
            await sendAll(message, client)
    elif message.content.startswith(Changeble.syntax):
        message.content = message.content.replace(Changeble.syntax, '')
        await Command_Manager.command_manager(message, client)

client.run(Changeble.token)
