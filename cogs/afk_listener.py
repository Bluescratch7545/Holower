import discord
from discord.ext import commands

from cogs.afk_Users import load_afk

class AfkListener(commands.Cog):
    def __init__(self, bot):
        self.bot = bot
        
    @commands.Cog.listener()
    async def on_message(self, message: discord.Message):
        afkUsers = load_afk()
        if message.author.bot:
            return
        
        if str(message.author.id) in afkUsers:
            afk_data = afkUsers[str(message.author.id)]

            await message.channel.send(
                f"<@{message.author.id}>, you are currently AFK for {afk_data['message']}, <t:{afk_data['time']}:R>. \n Do you want to remove your AFK status? If yes do /afk remove."
            )
            return
        
        for mentioned_user in message.mentions:
            if str(mentioned_user.id) in afkUsers:
                afk_data = afkUsers[str(mentioned_user.id)]
                
                await message.channel.send(
                    f"{mentioned_user.display_name} is currently AFK for {afk_data["message"]} - <t:{afk_data["time"]}:R>"
                )
                
                
async def setup(bot):
    await bot.add_cog(AfkListener(bot))