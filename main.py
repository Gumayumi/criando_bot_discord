import discord 
from discord.ext import commands, tasks

intents = discord.Intents.all()
bot = commands.Bot(".", intents=intents)

@bot.event
async def on_ready():
    print("Bot inicializado com sucesso")

@bot.command()
async def Oi(ctx: commands.Context):
    nome = ctx.author.name
    await ctx.reply(f"Olá, {nome}, tudo bem?")

@bot.command()
async def falar(ctx:commands.Context, *,texto):
    await ctx.send(texto)

@bot.command()
async def somar(ctx:commands.Context, num1:int, num2:int):
    resultado = num1 + num2
    await ctx.send(f"A soma entre {num1} e {num2} é igual a {resultado} ")

@bot.command()
async def dado(ctx):
    import random
    await ctx.send(f"Você tirou {random.randint(1,6)}")


@tasks.loop(hours=1)
async def enviar_mensagem():
    canal = bot.get_channel(1465860435403341997)
    await canal.send("$w")

