import discord
from discord.ext import commands
from discord.ui import Button, View

# ====== НАСТРОЙКИ ======
TOKEN = "MTQ4MzUyNTMxNDI2NDAzOTUwNQ.Gp5qMn.SBw0iSodVZZzPQCXtRIQuYtQvChLqE-EHc3voM"
GUILD_ID = 1487720400069853184  # ID сервера
CHANNEL_ID = 1487727440783605760  # ID канала #верификация
ROLE_NAME = "Good Russia"
MESSAGE_TEXT = "Привет дорогой игрок! Рады тебя тут видеть! Чтобы начать свой путь на Good Russia нажми на кнопку ниже."
# =======================

intents = discord.Intents.default()
intents.guilds = True
intents.members = True  # нужно для выдачи роли

bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    print(f'Бот запущен как {bot.user}')

    guild = bot.get_guild(GUILD_ID)
    if guild is None:
        print("Сервер не найден!")
        return

    channel = guild.get_channel(CHANNEL_ID)
    if channel is None:
        print("Канал не найден!")
        return

    # Кнопка
    button = Button(label="✅Получить роль", style=discord.ButtonStyle.green)

    async def button_callback(interaction):
        role = discord.utils.get(guild.roles, name=ROLE_NAME)
        if role is None:
            await interaction.response.send_message("Роль не найдена", ephemeral=True)
            return
        await interaction.user.add_roles(role)
        await interaction.response.send_message("Тебе выдана роль!", ephemeral=True)

    button.callback = button_callback
    view = View()
    view.add_item(button)

    # Отправляем сообщение
    await channel.send(MESSAGE_TEXT, view=view)

bot.run(TOKEN)