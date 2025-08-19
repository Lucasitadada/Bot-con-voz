import discord
from discord.ext import commands
import requests
import pyttsx3

engine = pyttsx3.init()

intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    print(f'We have logged in as {bot.user}')

@bot.command()
async def hello(ctx):
    await ctx.send(f'Hola, soy {bot.user}!')

@bot.command()
async def Muchacho(ctx):
    await ctx.send("Estoy orgulloso de ti muchacho")



def get_fact() -> str:
    base_url = "https://uselessfacts.jsph.pl/random.json?language=en"
    response = requests.get(base_url)
    if response.status_code == 200:
        data = response.json()
        return data.get("text", "No se pudo obtener el dato.")
    else:
        return("No se pudp obtener la información. Por favor, inténtalo más tarde.")



def speak(text: str):
    engine.say(text)
    engine.runAndWait()

@bot.command()
async def fact(ctx):
    random_fact = get_fact()
    await ctx.send(f"Aqui tienes un dato curioso: {random_fact}")
    speak(random_fact)

bot.run("Token")
