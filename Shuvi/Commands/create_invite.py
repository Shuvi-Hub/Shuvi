import asyncio

import discord

import Changeble


async def create_invite(message, feedback):
	try:
		for TextChannel in message.guild.text_channels:
			if str(TextChannel) != '':
				invite = TextChannel
				break
		await invite.create_invite(max_age=900, max_uses=1, reason='Jemand will dem Server beiterten')
		if feedback is True:
			async with message.channel.typing():
				await asyncio.sleep(0.25)
			await message.channel.send(embed=discord.Embed(
				description=f'Einen einladungs [Link]({await message.channel.create_invite(max_age=1200, max_uses=1, reason=f"{message.author} wollte den Invite")}) \r\n'
				            f'ps der is nur 15 Min haltbar', colour=Changeble.invite_color), delete_after=1200)
		else:
			print(await message.channel.create_invite(max_uses=1, reason=f'{message.author} hat mein Daddy eingeladen'))
	except discord.errors.Forbidden:
		try:
			await message.channel.send(embed=discord.Embed(description='Mir wurden leider die rechte von '
			                                                           f'{message.guild.owner.mention}'
			                                                           ' vorenthalten', colour=Changeble.error_color)
			                           , delete_after=5)
		except discord.errors.Forbidden:
			await message.guild.leaf()
