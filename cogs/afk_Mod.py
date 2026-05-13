import discord
from discord.ext import commands
from discord import app_commands
from cogs.afk_Users import load_afk
from cogs.afk_Users import save_afk
from cogs.afk_Users import emptyListPrefab
import time

afkUsers = load_afk()

class AfkModGroup(app_commands.Group):
    def __init__(self):
        super().__init__(name="afk-mod", description="AFK system")
        
    @app_commands.command(name="add", description="Sets someones AFK status")
    async def afk_add(self, interaction: discord.Interaction, user: discord.User, message: str):
        if not any(role.name == ("Mod" or "Owner") for role in interaction.guild.get_member(interaction.user.id).roles):
            await interaction.response.send_message(
                f"You do not have the required permissions!",
                ephemeral=True
            )
            return
    
        if user.id in afkUsers:
            await interaction.response.send_message(
                f"`{user.id}`is already AFK! Message: {afkUsers[user.id]["message"]}. Please use /afk change or /afk remove first!",
                ephemeral=True
            )
            return
    
        afkUsers[user.id] = {
            "message": message,
            "time": int(time.time())
        }
        save_afk(afkUsers)
    
        await interaction.response.send_message(f"AFK set. Reason: {message}")
    
    @app_commands.command(name="change", description="Change someones AFK status")
    async def afk_change(self, interaction: discord.Interaction, user: discord.User, message: str):
        if not any(role.name == ("Mod" or "Owner") for role in interaction.guild.get_member(interaction.user.id).roles):
            await interaction.response.send_message(
                f"You do not have the required permissions!",
                ephemeral=True
            )
            return

        if user.id not in afkUsers:
            await interaction.response.send_message(
                f"<@{interaction.user.id}>, i cannot change their AFK status because that person is not AFK!",
                ephemeral=True
            )

        if message in afkUsers.get(user.id):
            await interaction.response.send_message(
                f"<@{interaction.user.id}>, i cannot set their AFK status to {message}. Reason: Their current message ({afkUsers.get(user.id)}) is the same as the new message ({message})!",
                ephemeral=True
                )
            return

        afkUsers[user.id] = {
            "message": message
        }
        save_afk(afkUsers)
    
        await interaction.response.send_message(
            f"<@{user.id}>, their AFK status is now {message}"
        )

    @app_commands.command(name="remove", description="Removes your AFK status")
    async def afk_remove(self, interaction: discord.Interaction, user: discord.User):
        if not any(role.name == ("Mod" or "Owner") for role in interaction.guild.get_member(interaction.user.id).roles):
            await interaction.response.send_message(
                f"You do not have the required permissions!",
                ephemeral=True
            )
            return
    
        if str(user.id) not in afkUsers:
            await interaction.response.send_message(
                f"<@{interaction.user.id}>, i cannot remove AFK status because they are not afk!",
                ephemeral=True
            )
            return
    
        await interaction.response.send_message(
            f"Welcome back <@{user.id}>! I removed your AFK status, you were afk for {afkUsers[user.id]["time"]}. Your afk was removed by <@{interaction.user.id}>"
        )
        del afkUsers[user.id]
        save_afk(afkUsers)
    
    @app_commands.command(name="get", description="Gets all the afk people.")
    async def afk_get(self, interaction: discord.Interaction):
        if not any(role.name == ("Mod" or "Owner") for role in interaction.guild.get_member(interaction.user.id).roles):
            await interaction.response.send_message(
                f"You do not have the required permissions!",
                ephemeral=True
            )
            return
    
        if afkUsers.items() == emptyListPrefab.items():
            await interaction.response.send_message(
                f"List AFKUSERS is empty!",
                ephemeral=True
            )
            return
    
        msg = ""
        
        for user, data in afkUsers.items():
            if interaction.guild.get_member(int(user)) is None:
                msg += f"<@unkown_user>: {data["message"]}\n"
            else:
                msg += f"{interaction.guild.get_member(int(user)).display_name}: {data["message"]}, <t:{data["time"]}:R>\n"
            
        await interaction.response.send_message(
            f"{msg}",
            ephemeral=True
        )
    
    @app_commands.command(name="get-old-test")
    async def get_old_test(self, interaction: discord.Interaction):
        if not interaction.user.id == 1389274198052175976:
            await interaction.response.send_message(
                f"You do not have the required permissions!",
                ephemeral=True
            )
            return
    
        await interaction.response.send_message(
            f"{afkUsers.items()}",
            ephemeral=True
        )
        
class AfkMod(commands.Cog):
    def __init__(self, bot):
        self.bot = bot
        bot.tree.add_command(AfkModGroup())
        
async def setup(bot):
    await bot.add_cog(AfkMod(bot))