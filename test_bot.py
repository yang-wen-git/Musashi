from google import genai
from dotenv import load_dotenv
import discord
from discord.ext import commands
import os

load_dotenv()
client= genai.Client()
token = os.getenv("DISCORD_TOKEN")

intents = discord.Intents.default()
intents.message_content = True
intents.members = True
intents.messages = True

bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    print(f"We have logged in as {bot.user}")

bot.run(token)
# prompt="Who won league of legends last year?"
# prompt += "\n provide a detailed answer with statistics. Keep it concise and short"
#
# response = client.models.generate_content(
#     model = "gemini-2.5-flash",
#     contents = prompt
# )
#
# if response != None:
#     print(response.text)
# else:
#     print("No response received.")