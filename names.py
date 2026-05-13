import discord

async def fix_names(member: discord.Member):
    name = member.display_name
    
    if any(role.name == "Holowed" for role in member.roles): return
    
    if "| Holowite" in name:
        new_name = name.replace("| Holowite", "| Holowed")
        
    else:
        new_name = f"{name} | Holowed"
    
    new_name = new_name[:32]
    
    try:
        await member.edit(nick=new_name)
    except discord.Forbidden:
        print(f"No permission to edit {member}")