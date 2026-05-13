import discord
from discord.ext import commands
from discord import app_commands    
import os
from dotenv import load_dotenv
from datetime import datetime, timezone, timedelta
import asyncio
import random

from cogs.channel_parser import save_channel, load_channel
from names import fix_names

load_dotenv("token.env")
DISCORD_BOT_TOKEN = os.getenv("DISCORD_BOT_TOKEN")

intents = discord.Intents.default()
intents.message_content = True
intents.members = True

bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    await bot.load_extension("cogs.afk_base")
    await bot.load_extension("cogs.afk_listener")
    await bot.load_extension("cogs.afk_Mod")
    await bot.load_extension("cogs.channel")
    synced = await bot.tree.sync()
    print(f"Synced {len(synced)} command(s)")
    bot.loop.create_task(holowing_scheduler())
    print("Created scheduling task!")
    print(f"Logged in as {bot.user}")
    
    
##@bot.tree.command(name="hello", description="Test, if you see this DM me")
##async def hello(interaction: discord.Interaction):
##    await interaction.response.send_message("Hello")

# AUTO-HOLOWING-DEFINITION-FUNCTION -- DOES NOT WORK
async def holowing_scheduler():

    await bot.wait_until_ready()

    print("Scheduler started!")

    while not bot.is_closed():

        try:

            now = datetime.now(timezone.utc)

            print(f"NOW: {now}")

            target = now.replace(
                hour=20,
                minute=0,
                second=1,
                microsecond=0
            )

            if now > target:
                target += timedelta(days=1)

            sleep_seconds = (target - now).total_seconds()

            print(f"Sleeping for {sleep_seconds} seconds")

            await asyncio.sleep(sleep_seconds)

            print("EVENT TRIGGERED")
            scores = {}

            channelDat = load_channel()

            for channelIdentifier in channelDat["channel_ids"]:

                print(f"Trying channel {channelIdentifier}")

                channel = bot.get_channel(channelIdentifier)

                print(channel)

                if channel:
                    featured: discord.Member
                    
                    for member in bot.get_all_members():
                        member: discord.Member
                        if any(role.name in ("Holowed", "Og Holowed") for role in member.roles):
                            continue
                        
                        scores[member] = random.uniform(0, 2)
                        
                    if scores:
                        featured = max(scores, key=scores.get)
                        
                        

                    await channel.send(
                        f"<@&1498812776150339745> \nCOME AND PREPARE THYSELVES FOR THE HOLOWING HAS COME!\nTOGETHER, WITH OUR VOICES TO CRY SUFFERING WE CHANT ITS HOLY NAME\nfeatured: <@{featured.id}>",
                        file=discord.File("ScreenRecording_07-20-2025_19-30-31_1-11-2.mov")
                    )
                    
                    role = discord.utils.get(channel.guild.roles, name="Holowed")
                    await fix_names(featured)
                    
                    await featured.add_roles(role)

        except Exception as e:

            print(f"SCHEDULER ERROR: {e}")
    
bot.run(DISCORD_BOT_TOKEN)