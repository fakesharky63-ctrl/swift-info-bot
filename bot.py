import os
import discord
from discord import app_commands
from discord.ext import commands

TOKEN = os.getenv("DISCORD_TOKEN")
VERIFIED_ROLE_ID = 0

class RulesView(discord.ui.View):
    def __init__(self):
        super().__init__(timeout=None)

    @discord.ui.button(label="أوافق على القوانين ✅", style=discord.ButtonStyle.success, custom_id="accept_rules_btn")
    async def accept_rules(self, interaction: discord.Interaction, button: discord.ui.Button):
        if VERIFIED_ROLE_ID != 0 and interaction.guild:
            role = interaction.guild.get_role(VERIFIED_ROLE_ID)
            if role:
                if role in interaction.user.roles:
                    await interaction.response.send_message("أنت موافق على القوانين ولديك الرتبة بالفعل!", ephemeral=True)
                    return
                await interaction.user.add_roles(role)
                await interaction.response.send_message("تمت الموافقة على القوانين وإعطاؤك الرتبة بنجاح! أهلاً بك.", ephemeral=True)
                return
        await interaction.response.send_message("شكراً لموافقتك على قوانين السيرفر! أهلاً بك معنا.", ephemeral=True)

class SwiftBot(commands.Bot):
    def __init__(self):
        intents = discord.Intents.default()
        super().__init__(command_prefix="!", intents=intents)

    async def setup_hook(self):
        self.add_view(RulesView())
        await self.tree.sync()

bot = SwiftBot()

@bot.event
async def on_ready():
    print(f"Logged in as {bot.user} (ID: {bot.user.id})")

@bot.tree.command(name="rules", description="عرض قوانين السيرفر مع زر الموافقة")
@app_commands.checks.has_permissions(administrator=True)
async def rules(interaction: discord.Interaction):
    embed = discord.Embed(
        title="📜 قوانين السيرفر",
        description=(
            "**1.** احترام جميع الأعضاء والإدارة وعدم الإساءة أو السب.\n"
            "**2.** يمنع النشر أو الترويج لأي روابط أو سيرفرات أخرى.\n"
            "**3.** الالتزام بمحتوى كل قناة وعدم السبام.\n"
            "**4.** يمنع النقاش في المواضيع السياسية أو الدينية المثيرة للجدل.\n\n"
            "*بالضغط على الزر بالأسفل فأنت تؤكد قراءتك وموافقتك على جميع القوانين.*"
        ),
        color=discord.Color.blue()
    )
    embed.set_footer(text="Swift info • إدارة السيرفر")
    if interaction.channel:
        await interaction.channel.send(embed=embed, view=RulesView())
        await interaction.response.send_message("تم إرسال رسالة القوانين بنجاح!", ephemeral=True)
    else:
        await interaction.response.send_message("تعذر إرسال الرسالة في هذه القناة.", ephemeral=True)

if TOKEN:
    bot.run(TOKEN)
else:
    print("Error: DISCORD_TOKEN environment variable is not set.")
