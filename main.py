from keep_alive import keep_alive
keep_alive()

import os
import random
import discord
from discord.ext import commands
from discord import app_commands
from datetime import timedelta

# ---------------- INTENTS ----------------
intents = discord.Intents.default()
intents.message_content = True
intents.members = True

# ---------------- BOT ----------------
class Bot(commands.Bot):
    def __init__(self):
        super().__init__(command_prefix="9", intents=intents)

    async def setup_hook(self):
        await self.tree.sync()

bot = Bot()

@bot.event
async def on_ready():
    print(f"Conectado como {bot.user}")

# ==================================================
#                  FUNCIONES ÚTILES
# ==================================================

def basic_embed(title, description, color=discord.Color.blue()):
    return discord.Embed(title=title, description=description, color=color)

# ==================================================
#                 INTERACTIVOS
# ==================================================

@bot.tree.command(name="avatar")
async def avatar(interaction: discord.Interaction, user: discord.User = None):
    user = user or interaction.user
    embed = basic_embed("Avatar", user.mention)
    embed.set_image(url=user.display_avatar.url)
    await interaction.response.send_message(embed=embed)

@bot.tree.command(name="banner")
async def banner(interaction: discord.Interaction, user: discord.User = None):
    user = user or interaction.user
    user = await bot.fetch_user(user.id)
    if user.banner:
        embed = basic_embed("Banner", user.mention)
        embed.set_image(url=user.banner.url)
        await interaction.response.send_message(embed=embed)
    else:
        await interaction.response.send_message("Ese usuario no tiene banner.")

async def action(interaction, user, text):
    embed = basic_embed("Interacción", f"{interaction.user.mention} {text} {user.mention}")
    await interaction.response.send_message(embed=embed)

@bot.tree.command(name="hug")
async def hug(interaction: discord.Interaction, user: discord.Member):
    await action(interaction, user, "abraza a")

@bot.tree.command(name="kiss")
async def kiss(interaction: discord.Interaction, user: discord.Member):
    await action(interaction, user, "besa a")

@bot.tree.command(name="slap")
async def slap(interaction: discord.Interaction, user: discord.Member):
    await action(interaction, user, "le da una bofetada a")

@bot.tree.command(name="pat")
async def pat(interaction: discord.Interaction, user: discord.Member):
    await action(interaction, user, "le da palmaditas a")

@bot.tree.command(name="cuddle")
async def cuddle(interaction: discord.Interaction, user: discord.Member):
    await action(interaction, user, "se acurruca con")

@bot.tree.command(name="poke")
async def poke(interaction: discord.Interaction, user: discord.Member):
    await action(interaction, user, "molesta a")

@bot.tree.command(name="8ball")
async def eightball(interaction: discord.Interaction, pregunta: str):
    respuestas = [
        "Sí", "No", "Tal vez", "Definitivamente",
        "No cuentes con ello", "Probablemente"
    ]
    embed = basic_embed("🎱 8Ball", random.choice(respuestas))
    await interaction.response.send_message(embed=embed)

@bot.tree.command(name="coinflip")
async def coinflip(interaction: discord.Interaction):
    await interaction.response.send_message(
        embed=basic_embed("🪙 Moneda", random.choice(["Cara", "Sello"]))
    )

@bot.tree.command(name="dice")
async def dice(interaction: discord.Interaction):
    await interaction.response.send_message(
        embed=basic_embed("🎲 Dado", f"Salió: {random.randint(1,6)}")
    )

@bot.tree.command(name="yesno")
async def yesno(interaction: discord.Interaction):
    await interaction.response.send_message(
        embed=basic_embed("Respuesta", random.choice(["Sí", "No"]))
    )

@bot.tree.command(name="rate")
async def rate(interaction: discord.Interaction, user: discord.Member):
    await interaction.response.send_message(
        embed=basic_embed("Rating", f"{user.mention} es {random.randint(1,10)}/10")
    )

@bot.tree.command(name="compliment")
async def compliment(interaction: discord.Interaction, user: discord.Member):
    frases = [
        "eres increíble",
        "tienes buen estilo",
        "caes bien",
        "eres crack"
    ]
    await interaction.response.send_message(
        embed=basic_embed("💖", f"{user.mention}, {random.choice(frases)}")
    )

@bot.tree.command(name="userinfo")
async def userinfo(interaction: discord.Interaction, user: discord.Member = None):
    user = user or interaction.user
    embed = basic_embed("Usuario", user.mention)
    embed.add_field(name="ID", value=user.id)
    embed.add_field(name="Cuenta creada", value=user.created_at.date())
    await interaction.response.send_message(embed=embed)

@bot.tree.command(name="serverinfo")
async def serverinfo(interaction: discord.Interaction):
    g = interaction.guild
    embed = basic_embed("Servidor", g.name)
    embed.add_field(name="Miembros", value=g.member_count)
    embed.add_field(name="ID", value=g.id)
    await interaction.response.send_message(embed=embed)

@bot.tree.command(name="say")
async def say(interaction: discord.Interaction, mensaje: str):
    await interaction.response.send_message(mensaje)

# ==================================================
#                 MODERACIÓN
# ==================================================

@bot.tree.command(name="kick")
@app_commands.checks.has_permissions(kick_members=True)
async def kick(interaction: discord.Interaction, user: discord.Member):
    await user.kick()
    await interaction.response.send_message("Usuario expulsado.")

@bot.tree.command(name="ban")
@app_commands.checks.has_permissions(ban_members=True)
async def ban(interaction: discord.Interaction, user: discord.Member):
    await user.ban()
    await interaction.response.send_message("Usuario baneado.")

@bot.tree.command(name="mute")
@app_commands.checks.has_permissions(moderate_members=True)
async def mute(interaction: discord.Interaction, user: discord.Member, minutos: int):
    until = discord.utils.utcnow() + timedelta(minutes=minutos)
    await user.timeout(until)
    await interaction.response.send_message("Usuario muteado.")

@bot.tree.command(name="purge")
@app_commands.checks.has_permissions(manage_messages=True)
async def purge(interaction: discord.Interaction, cantidad: int):
    await interaction.channel.purge(limit=cantidad)
    await interaction.response.send_message("Mensajes borrados.", ephemeral=True)

@bot.tree.command(name="block")
@app_commands.checks.has_permissions(manage_channels=True)
async def block(interaction: discord.Interaction):
    await interaction.channel.set_permissions(
        interaction.guild.default_role,
        send_messages=False
    )
    await interaction.response.send_message("Canal bloqueado.")

@bot.tree.command(name="unblock")
@app_commands.checks.has_permissions(manage_channels=True)
async def unblock(interaction: discord.Interaction):
    await interaction.channel.set_permissions(
        interaction.guild.default_role,
        send_messages=True
    )
    await interaction.response.send_message("Canal desbloqueado.")

# ---------------- RUN ----------------
bot.run(os.environ["DISCORD_TOKEN"])
