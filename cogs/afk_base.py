import discord
from discord.ext import commands
from discord import app_commands
from cogs.afk_Users import load_afk
from cogs.afk_Users import save_afk
from cogs.afk_Users import emptyListPrefab
import time

afkUsers = load_afk()

class AfkGroup(app_commands.Group):
    def __init__(self):
        super().__init__(name="afk", description="AFK system")
        
    @app_commands.command(name="add", description="Sets your AFK status")
    async def afk_add(self, interaction: discord.Interaction, message: str):
    
        user = str(interaction.user.id)
    
        if user in afkUsers:
            await interaction.response.send_message(
                f"You are already AFK! Message: {afkUsers[user]["message"]}. Please use /afk change or /afk remove first!",
                ephemeral=True
            )
            return
    
        afkUsers[user] = {
            "message": message,
            "time": int(time.time())
        }
        save_afk(afkUsers)
    
        await interaction.response.send_message(f"AFK set. Reason: {message}")
    
    @app_commands.command(name="change", description="Changes your AFK status")
    async def afk_change(self, interaction: discord.Interaction, message: str):
        user = interaction.user.id

        if user not in afkUsers:
            await interaction.response.send_message(
                f"<@{user}>, i cannot change your AFK status because you are not AFK!",
                ephemeral=True
            )

        if message in afkUsers.get(user):
            await interaction.response.send_message(
                f"<@{user}>, i cannot set your AFK status to {message}. Reason: Your current message ({afkUsers.get(user)}) is the same as the new message ({message})!",
                ephemeral=True
                )
            return

        afkUsers[user] = {
            "message": message
        }
        save_afk(afkUsers)
    
        await interaction.response.send_message(
            f"<@{user}>, your AFK status is now {message}"
        )

    @app_commands.command(name="remove", description="Removes your AFK status")
    async def afk_remove(self, interaction: discord.Interaction):
        user = str(interaction.user.id)
    
        if user not in afkUsers:
            await interaction.response.send_message(
                f"<@{user}>, i cannot remove AFK status because you are not afk!",
                ephemeral=True
            )
            return
    
        await interaction.response.send_message(
            f"Welcome back <@{user}>! I removed your AFK status, you were afk for <t:{afkUsers[user]["time"]}:R>"
        )
        del afkUsers[user]
        save_afk(afkUsers)
        
class AfkBase(commands.Cog):
    def __init__(self, bot):
        self.bot = bot
        bot.tree.add_command(AfkGroup())
        
async def setup(bot):
    await bot.add_cog(AfkBase(bot))