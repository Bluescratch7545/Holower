import discord
from discord.ext import commands
from discord import app_commands

from cogs.channel_parser import load_channel, save_channel
from names import fix_names

class ChannelListener(app_commands.Group):
    def __init__(self, bot):
        self.bot = bot
        super().__init__(name="hollowing-channel", description="Sets the default holowing channel")
        
    @app_commands.command(name="set", description="Sets the default Holowing channel")
    async def holowing_channel_set(self, interaction: discord.Interaction, channel: discord.TextChannel):
        if not any(role.name in ("Owner", "Mod") for role in interaction.guild.get_member(interaction.user.id).roles):
            await interaction.response.send_message(
                f"You do not have the required permissions!",
                ephemeral=True
            )
            return
        
        channelDat = load_channel()
        
        if channel.id in channelDat["channel_ids"]:
            await interaction.response.send_message(
                f"{channel} is already set as the default holowing channel!",
                ephemeral=True
            )
            return
        
        channelDat["channel_ids"].append(channel.id)
        save_channel(channelDat)
        await interaction.response.send_message(
            f"Channel {channel.name} with the ID of {channel.id} is now set as the default holowing channel!"
        )
        
        
    @app_commands.command(name="execute", description="Runs the holowing procedure, do not use unless timed event failed.")
    async def holowing_channel_execute(self, interaction: discord.Interaction, featured: discord.Member):
        if not any(role.name in ("Owner", "Mod") for role in interaction.guild.get_member(interaction.user.id).roles):
            await interaction.response.send_message(
                f"You do not have the required permissions!",
                ephemeral=True
            )
            return
        channelDat = load_channel()
        
        for channelIdentifier in channelDat["channel_ids"]:
            
            channel = self.bot.get_channel(channelIdentifier)
            
            channel: discord.TextChannel
            
            try:
                await channel.send(
                    f"<@&1498812776150339745> \nCOME AND PREPARE THYSELVES FOR THE HOLOWING HAS COME!\nTOGETHER, WITH OUR VOICES TO CRY SUFFERING WE CHANT ITS HOLY NAME\nfeatured: <@{featured.id}>",
                    file=discord.File("ScreenRecording_07-20-2025_19-30-31_1-11-2.mov")
                )
                role = discord.utils.get(channel.guild.roles, name="Holowed")
                await featured.add_roles(role)
                await fix_names(featured)
                await interaction.response.send_message(
                    f"Successfully triggered holowing in channel {channel} with the id of {channel.id}",
                    ephemeral=True
                )
            
            except Exception as e:
                await interaction.response.send_message(
                    f"Failed to trigger Holowing, {e}"
                )
    
class Channel(commands.Cog):
    def __init__(self, bot):
        self.bot = bot
        bot.tree.add_command(ChannelListener(bot))
        
async def setup(bot):
    await bot.add_cog(Channel(bot))