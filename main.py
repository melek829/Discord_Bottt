import discord
from discord.ext import commands

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix='$', intents=intents)

@bot.event
async def on_ready():
    print(f'{bot.user} olarak giriş yaptık')

@bot.command()
async def hello(ctx):
    await ctx.send(f'Merhaba! Ben {bot.user}, bir Discord sohbet botuyum!')

@bot.command()
async def heh(ctx, count_heh = 5):
    await ctx.send("he" * count_heh)

@bot.command()
async def nasılsın(ctx):
    await ctx.send(f'Ben bir yapay zekayım benim duygularım yok')

@bot.command()
async def hangi_takımlısın(ctx):
    await ctx.send(f'Ben robotsporluyum')

@bot.command()
async def en_sevdiğin_ders_ne(ctx):
    await ctx.send(f'tabiki matematikk mesela 2+2=22')

@bot.command()
async def adin_ne(ctx):
    await ctx.send(f'adim abuzer')



bot.run(")
