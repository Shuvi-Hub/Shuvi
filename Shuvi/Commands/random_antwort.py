import asyncio
import random

import discord

import Changeble


def is_not_pinned(message):
    return not message.pinned


async def random_antwort(message):
    try:
        args = message.content.split(' ')
        if len(args) >= 2:
            frage = ' '.join(args[1:])
            antwort = random.choice(Changeble.antworten)
            if not antwort == 'Error, ErRor, ERRoR, ERROR':
                async with message.channel.typing():
                    await asyncio.sleep(2)
                    message = await message.channel.send('Lass mich kurz überlegen...')
                    async with message.channel.typing():
                        await asyncio.sleep(2)
                        await message.edit(content='Mmmm... Ich bin der Meinung...')
                        await asyncio.sleep(2)
                        await message.edit(content=f'Die Antwort auf die frage `{frage}` lautet: `{antwort}`')
                await asyncio.sleep(3)
                await message.delete()
            else:
                message = await message.channel.send('**' + antwort + '**')
                rb: int = 0
                await asyncio.sleep(3.5)
                while rb < 100:
                    await message.edit(content=f'**REBOOTING...{rb}%**')
                    if rb >= 91:
                        rb = 100
                        await message.edit(content=f'**REBOOTING...{rb}%**')
                        await asyncio.sleep(1)
                    else:
                        while antwort == 'Error, ErRor, ERRoR, ERROR':
                            antwort = random.choice(Changeble.antworten)
                        rb += random.choice(Changeble.rb_pogress)
                    await asyncio.sleep(random.choice(Changeble.rb_time))
                    rd = 0
                    if rb == 100:
                        async with message.channel.typing():
                            await asyncio.sleep(2)
                            await message.edit(content='Ups... Ich glaube ich bin abgestürzt')
                            await asyncio.sleep(2)
                            await message.edit(content='Ahhh ich erinere mich...')
                        await asyncio.sleep(2)
                    while rd < 100 and rb == 100:
                        if rd == 96:
                            rd = 100
                        else:
                            rd += 6
                            await message.edit(content=f'**Restore Data...{rd}%**')
                            await asyncio.sleep(0.4)
                        if rd == 100:
                            await message.edit(content=f'**Restore Data...{rd}%**')
                            await asyncio.sleep(0.5)
                            async with message.channel.typing():
                                await asyncio.sleep(2)
                                await message.edit(content='Lass mich kurz überlegen...')
                                await asyncio.sleep(2)
                                await message.edit(content='Mmmm... Ich bin der Meinung...')
                                await asyncio.sleep(2)
                                await message.edit(content=f'Die Antwort auf die frage `{frage}` lautet: `{antwort}`')
                            await asyncio.sleep(5)
                            await message.delete()
        else:
            async with message.channel.typing():
                await asyncio.sleep(2)
            await message.channel.send(embed=discord.Embed(description='Du hast keine Frage gestellt!',
                                                           colour=Changeble.error_color), delete_after=3)
    except discord.errors.Forbidden:
        try:
            await message.channel.send(embed=discord.Embed(description='Mir wurden leider die rechte von '
                                                                       f'{message.guild.owner.mention}'
                                                                       ' vorenthalten', colour=Changeble.error_color)
                                       , delete_after=5)
        except discord.errors.Forbidden:
            await message.guild.leaf()
