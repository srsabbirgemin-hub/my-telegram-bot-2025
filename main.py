# Get toke from the environment variable
import os
from telegram import Bot
token = os.getenv("8791417354:AAGdpq-XIJaV70eQr-I55-DTdLGdw20CHrI")

bot = Bot(token)
CHAT_ID = "8528931469"
updates = bot.get_updates()
update = updates[0]
text = update.message.text
print(text)
