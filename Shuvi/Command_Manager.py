import discord

import Changeble
from Commands import say, help, userinfo, clear, random_antwort, unban, kick, global_chat, image_search, ping, ban, \
	invite, home, music, Test, create_invite
from New_Members import auto_role


async def sprache(message=None):
	if message == message:
		pass


async def command_manager(message, client):
	await sprache(message)
	if str(message.author) == Changeble.Meister:
		root = True
	else:
		root = False
	try:
		await message.delete()
	except discord.errors.NotFound:
		pass
	if message.content.lower().startswith('say'):
		await say.say(message)
		return
	elif message.content.lower().startswith('help'):
		await help.help(message, client)
		return
	elif message.content.lower().startswith('userinfo'):
		await userinfo.userinfo(message)
		return
	elif message.content.lower().startswith('clear'):
		await clear.clear(message, root)
		return
	elif message.content.lower().startswith('8ball'):
		await random_antwort.random_antwort(message)
		return
	elif message.content.lower().startswith('ban'):
		await ban.ban(message, root)
		return
	elif message.content.lower().startswith('unban'):
		await unban.unban(message, root)
		return
	elif message.content.lower().startswith('kick'):
		await kick.kick(message, root)
		return
	elif message.content.lower().startswith('addautorole'):
		await auto_role.addAutorole(message, root)
		return
	elif message.content.lower().startswith('removeautorole'):
		await auto_role.removeAutorole(message, root)
		return
	elif message.content.lower().startswith('addglobal'):
		await global_chat.addGlobal(message, root)
		return
	elif message.content.lower().startswith('removeglobal'):
		await global_chat.removeGlobal(message, root)
		return
	elif message.content.lower().startswith('hentai') or message.content.lower().startswith('pic'):
		await image_search.search_danbooru(message)
		return
	elif message.content.lower().startswith('invite'):
		await invite.invite(message)
		return
	elif message.content.lower().startswith('dev_invite'):
		feedback = False
		await create_invite.create_invite(message, feedback)
		return
	elif message.content.lower().startswith('create_invite'):
		feedback = True
		await create_invite.create_invite(message, feedback)
		return
	elif message.content.lower().startswith('ping'):
		await ping.ping(message, client)
		return
	elif message.content.lower().startswith('home'):
		await home.home(message, client)
		return
	elif message.content.lower().startswith('play'):
		await music.play(message, client)
		return
	elif message.content.lower().startswith('stop'):
		await music.stop(message)
		return
	elif message.content.lower().startswith('pause'):
		await music.pause(message)
		return
	elif message.content.lower().startswith('test'):
		await Test.test(message)
		return
	elif message.content.lower().startswith('resume'):
		await music.resume(message)
		return
	else:
		await message.channel.send(embed=discord.Embed(description='Es tut mir leid aber ich kann dich nicht '
		                                                           'verstehen. Bitte schau mal bei ' +
		                                                            Changeble.syntax + 'help', colour=Changeble.error_color), delete_after=7)
		message.content = ''
		await help.help(message)
