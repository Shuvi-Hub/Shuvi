import asyncio

import discord

import Changeble
from New_Members import auto_role
from Commands import say, help, userinfo, clear, random_antwort, unban, kick, global_chat, image_search, ping, ban, \
    invite, home


async def command_manager(message, client):
    if str(message.author) == Changeble.Meister:
        root = True
    else:
        root = False
    await message.delete()
    if message.content.lower().startswith('say'):
        await say.say(message)
        return
    if message.content.lower().startswith('help'):
        await help.help(message, client)
        return
    if message.content.lower().startswith('userinfo'):
        await userinfo.userinfo(message)
        return
    if message.content.lower().startswith('clear'):
        await clear.clear(message, root)
        return
    if message.content.lower().startswith('8ball'):
        await random_antwort.random_antwort(message)
        return
    if message.content.lower().startswith('ban'):
        await ban.ban(message, root)
        return
    if message.content.lower().startswith('unban'):
        await unban.unban(message, root)
        return
    if message.content.lower().startswith('kick'):
        await kick.kick(message, root)
        return
    if message.content.lower().startswith('addautorole'):
        await auto_role.addAutorole(message, root)
        return
    if message.content.lower().startswith('removeautorole'):
        await auto_role.removeAutorole(message, root)
        return
    if message.content.lower().startswith('addglobal'):
        await global_chat.addGlobal(message, root)
        return
    if message.content.lower().startswith('removeglobal'):
        await global_chat.removeGlobal(message, root)
        return
    if message.content.lower().startswith('hentai') or message.content.lower().startswith('pic'):
        await image_search.search_danbooru(message)
        return
    if message.content.lower().startswith('invite'):
        await invite.invite(message)
        return
    if message.content.lower().startswith('ping'):
        await ping.ping(message, client)
        return
    if message.content.lower().startswith('home'):
        await home.home(message, client)
        return
    else:
        mess = await message.channel.send(embed=discord.Embed(description='Es tut mir leid aber ich kann dich nicht '
                                                                          'verstehen. Bitte schau mal bei ' +
                                                              Changeble.syntax + 'help', colour=Changeble.error_color))
        await asyncio.sleep(4)
        await mess.delete()
        message.content = ''
        await help.help(message)
