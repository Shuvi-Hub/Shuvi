def ban_member_none(args):
	string = f'Upsi... ich glaube es gibt jemanden mit der ID {" ".join(args[2:])} gibt es garnicht'
	return string


def prermission_error(message):
	string = 'Upsi... ich glaube ich habe keine rechte von {message.guild.owner.mention} erhalten'
	return string
