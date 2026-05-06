import discord
from discord.ext import commands
import logging
from dotenv import load_dotenv
import shelve
import random
import time
import os

load_dotenv()
token = os.getenv('DISCORD_TOKEN')

handler = logging.FileHandler(filename='discord.log', encoding='utf-8', mode='w')

intents = discord.Intents.default()
intents.message_content = True
intents.members = True

bot = commands.Bot(command_prefix='!', intents=intents)

with shelve.open('slogans.db', writeback=True) as db:
    if "nice" not in db:
        db["nice"]= ["XXX is cool"]
    if "mean" not in db:
        db["mean"]= ["XXX sucks hard"]
    print(db["nice"])
    print(db["mean"])

@bot.event
async def on_ready():
    print(f"Hi Iam {bot.user.name} and I am ready to go ")
    print("Commands:", [c.name for c in bot.commands])

@bot.event
async def on_message(message):
    if message.author == bot.user:
        return

    # write nice things
    if "++" in message.content:
        print("++ detected")
        msg = message.content.split("++")
        print("removed ++")
        with shelve.open('slogans.db') as db:
            txt = random.choice(db["nice"]).replace("XXX", msg[0])
            print("replaced XXX")
            txt = txt.replace("YYY", message.author.mention)
            print("replaced YYY")
            await message.channel.send(f"{txt}")
            print("++ message was sent")

    # write mean things
    if "--" in message.content:
        print("-- detected")
        msg = message.content.split("--")
        print("removed --")
        # check if leo was insulted and if yes insulte the person trying to insult him
        if msg[0].__contains__(str(bot.application_id)):
            print("leo insulted")
            await message.channel.send(f" How Dare you Insult me the great {bot.user.name}")
            await message.channel.send(f"{message.author.mention}--")
            time.sleep(0.5)
            with shelve.open('slogans.db') as db:
                txt = random.choice(db["mean"]).replace("XXX", message.author.mention)
                print("replaced XXX")
                txt = txt.replace("YYY", bot.user.mention)
                print("replaced YYY")
                await message.channel.send(f"{txt}")
                print("-- message was sent")
        else:
            print("leo not insulted")
            with shelve.open('slogans.db') as db:
                txt = random.choice(db["mean"]).replace("XXX", msg[0])
                print("replaced XXX")
                txt = txt.replace("YYY", message.author.mention)
                print("replaced YYY")
                await message.channel.send(f"{txt}")
                print("-- message was sent")

    await bot.process_commands(message)

# !addnice command
@bot.command()
async def addnice(ctx, *, text):

    with shelve.open('slogans.db', writeback=True) as db:
        if text.__contains__("XXX"):
            db["nice"].append(text)
            print(db["nice"])
            await ctx.send(f"I now have {len(db["nice"])} nice slogans")
            print("added nice slogan")
        else:
            await ctx.send(f"{ctx.author.mention}This is NOT a valid slogan it doesn't include XXX")

# !addmean command
@bot.command()
async def addmean(ctx, *, text):

    with shelve.open('slogans.db', writeback=True) as db:
        if text.__contains__("XXX"):
            db["mean"].append(text)
            print(db["mean"])
            await ctx.send(f"I now have {len(db["mean"])} mean slogans")
            print("added mean slogan")
        else:
            await ctx.send(f"{ctx.author.mention}This is NOT a valid slogan it doesn't include XXX")

bot.run(token, log_handler=handler, log_level=logging.DEBUG)
