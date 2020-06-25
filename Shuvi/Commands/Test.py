import discord


async def test(message):
    embed = discord.Embed()
    embed.set_image(url='http://danbooru.donmai.us/posts/1380580')
    await message.channel.send(embed=embed)
