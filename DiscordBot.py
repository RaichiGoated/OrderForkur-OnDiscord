import discord
from discord.ext import commands, tasks
from discord.ui import Button, View, TextInput, Modal, Select
from discord import app_commands, TextStyle
import asyncio
from discord.utils import get

intents = discord.Intents.default()
intents.messages = True
intents.guilds = True
intents.members = True

class ViewPersistence(commands.Bot):
    def __init__(self):
        super().__init__(command_prefix="$", intents=discord.Intents.all(), description="No description")

    async def setup_hook(self):
        self.add_view(TicketOpening())

client = ViewPersistence()
bot = client

@bot.event
async def on_ready():

    print(f'We have logged in as {bot.user}')


    try:
        await asyncio.sleep(0.5)
        synced = await bot.tree.sync()
        print(f"synced {len(synced)} command(s)")
        print("-----------------------------")
    except Exception as e:
        print("Error: ", e)

@bot.command()
async def review(ctx):
    await ctx.message.delete()

    embed = discord.Embed(
        title="Lämna en recension",
        description=f"Lämna gärna en recension om hur du upplevde vår kundservice och våra priser!\n**Exempel:**\n\n> 10/10! Fantastisk service och bra priser!\n<#1406365570177433776>\n\n**När du är klar, stäng denna ticket.**",
        color=discord.Color.from_rgb(0,255,0)
    )
    await ctx.send(embed=embed)

@bot.command()
async def ticket(ctx):
    if ctx.author.id not in {963800294922289272, 1168162359479644271}:
        await ctx.message.delete()
        pass

    await ctx.message.delete()
    embed = discord.Embed(
        title="Starta Köp",
        description=f"Är du intresserad av att köpa Grow a Garden Pets? Öppna en ticket via knappen nedan, så guidar vi dig genom hela köpprocessen.",
        color=discord.Color.from_rgb(0,255,0)

    )
    await ctx.send(embed=embed, view=TicketOpening())

@bot.command()
async def ticket2(ctx):
    if ctx.author.id not in {963800294922289272, 1168162359479644271}:
        await ctx.message.delete()
        pass

    await ctx.message.delete()
    embed = discord.Embed(
        title="Support Ticket",
        description=f"Tryck på knappen nedan om du behöver support, har frågor, vill prata partnerskap eller samarbeten, eller vill ansöka om att bli moderator / seller. Så finns vi här för att hjälpa dig!",
        color=discord.Color.from_rgb(0,255,0)

    )
    await ctx.send(embed=embed, view=TicketOpening2())

class TicketOpening2(View):
    def __init__(self):
        super().__init__(timeout=None)

    @discord.ui.button(label="Starta Köp", style=discord.ButtonStyle.green, custom_id="OpeningTicket")
    async def OpeningTicketyeee(self, interaction: discord.Interaction, button: discord.ui.Button):
        guild = interaction.guild
        user = interaction.user

       
        allowed_roles = [1324034193038245898, 1345068472048291900] 

        overwrites = {
            guild.default_role: discord.PermissionOverwrite(view_channel=False), 
            user: discord.PermissionOverwrite(
                view_channel=True,
                send_messages=True,
                read_message_history=True,
                attach_files=True
            )
        }


        for role_id in allowed_roles:
            role = guild.get_role(role_id)
            if role:
                overwrites[role] = discord.PermissionOverwrite(
                    view_channel=True,
                    send_messages=True,
                    read_message_history=True,
                    attach_files=True
                )

        channel = await guild.create_text_channel(
            name=f"support-{user.name}",
            overwrites=overwrites,
            category=None  )

        await interaction.response.send_message(
            f"{channel.mention}", ephemeral=True
        )

        embed = discord.Embed(
            title="Vänta på svar från Admins",
            description=f"Följ alla instruktioner från administratörerna för att göra processen så enkel och smidig som möjligt.",
            color=discord.Color.from_rgb(0,255,0))
        

        await channel.send(content=f"{user.mention}", embed=embed, view=CloseTicket())

class TicketOpening(View):
    def __init__(self):
        super().__init__(timeout=None)

    @discord.ui.button(label="Starta Köp", style=discord.ButtonStyle.green, custom_id="OpeningTicket")
    async def OpeningTicketyeee(self, interaction: discord.Interaction, button: discord.ui.Button):
        guild = interaction.guild
        user = interaction.user

       
        allowed_roles = [1324034193038245898, 1345068472048291900] 

        overwrites = {
            guild.default_role: discord.PermissionOverwrite(view_channel=False), 
            user: discord.PermissionOverwrite(
                view_channel=True,
                send_messages=True,
                read_message_history=True,
                attach_files=True
            )
        }


        for role_id in allowed_roles:
            role = guild.get_role(role_id)
            if role:
                overwrites[role] = discord.PermissionOverwrite(
                    view_channel=True,
                    send_messages=True,
                    read_message_history=True,
                    attach_files=True
                )

        channel = await guild.create_text_channel(
            name=f"ticket-{user.name}",
            overwrites=overwrites,
            category=None  )

        await interaction.response.send_message(
            f"{channel.mention}", ephemeral=True
        )

        embed = discord.Embed(
            title="Vilka Grow a garden pets vill du köpa?",
            description=f"Skriv exakt vad du vill köpa, så får du summan och numret att swisha till. När betalningen är genomförd, adda KunzosMarket på Roblox, och vi ser till att ditt köp levereras snabbt.",
            color=discord.Color.from_rgb(0,255,0))
        

        await channel.send(content=f"{user.mention}", embed=embed, view=CloseTicket())

class CloseTicket(View):
    def __init__(self):
        super().__init__(timeout=None)

    @discord.ui.button(label="Stäng ticket", style=discord.ButtonStyle.red, custom_id="ClosingTicket")
    async def Closiungticketttt(self, interaction: discord.Interaction, button: discord.ui.Button):
        await interaction.channel.delete()

client.run("")
