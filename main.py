"""
This file runs the discord bot
"""
import os
import discord
from discord.ext import commands
from dotenv import load_dotenv
from plot_features import plot_features
from plot_history import plot_history
from plot_forecast import plot_forecast
from plot_selection import plot_selection
from plot_pressure import plot_pressure
from plot_pca import plot_pca
from model import collect, update, forecast
import asyncio


load_dotenv()
token = os.getenv("BUDDY_TOKEN")
guild_id = os.getenv("GUILD_ID")

if not token or not guild_id:
    raise RuntimeError("Set DISCORD_TOKEN and GUILD_ID in your .env")

guild = discord.Object(id=int(guild_id))


class MyBot(commands.Bot):
    async def setup_hook(self):
        await self.tree.sync(guild=guild)


intents = discord.Intents.default()
bot = MyBot(command_prefix="!", intents=intents)


@bot.event
async def on_ready():
    print(f"Online as {bot.user}")


@bot.tree.command(name="ping", description="Check that the bot is responding", guild=guild)
async def ping(interaction: discord.Interaction):
    await interaction.response.send_message("Pong!")


@bot.tree.command(name="features", description="Send the feature importance plot", guild=guild)
async def features(interaction: discord.Interaction):
    await interaction.response.defer()
    plot_features()
    await interaction.followup.send(file=discord.File("images/features.jpg"))


@bot.tree.command(name="history", description="Send the migraine history plot", guild=guild)
async def features(interaction: discord.Interaction):
    await interaction.response.defer()
    plot_history()
    await interaction.followup.send(file=discord.File("images/history.jpg"))


@bot.tree.command(name="forecast", description="Send the migraine forecast plot", guild=guild)
async def features(interaction: discord.Interaction):
    await interaction.response.defer()
    update()
    forecast()
    plot_forecast()
    await interaction.followup.send(file=discord.File("images/forecast.jpg"))


@bot.tree.command(name="status", description="Save migraine status", guild=guild)
async def collect_command(interaction: discord.Interaction, status: str):
    await interaction.response.defer()
    await asyncio.to_thread(collect, status)
    await interaction.followup.send(f"Status recorded as {status}.")


@bot.tree.command(name="selection", description="Send the model selection plot", guild=guild)
async def features(interaction: discord.Interaction):
    await interaction.response.defer()
    plot_selection()
    await interaction.followup.send(file=discord.File("images/selection.jpg"))


@bot.tree.command(name="pca", description="Send the pca plot", guild=guild)
async def features(interaction: discord.Interaction):
    await interaction.response.defer()
    plot_pca()
    await interaction.followup.send(file=discord.File("images/pca.jpg"))


@bot.tree.command(name="pressure", description="Send the pressure plot", guild=guild)
async def features(interaction: discord.Interaction):
    await interaction.response.defer()
    plot_pressure()
    await interaction.followup.send(file=discord.File("images/pressure.jpg"))

bot.run(token)



