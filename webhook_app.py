from telegram import Update
from telegram.ext import ApplicationBuilder, ContextTypes, MessageHandler, filters
import os

BOT_TOKEN = os.getenv("BOT_TOKEN")
SOURCE_CHAT_ID = int(os.getenv("SOURCE_CHAT_ID", "-1000000000000"))
TARGET_CHAT_ID = int(os.getenv("TARGET_CHAT_ID", "-1003147638132"))

mensagens_enviadas = []
ultimo_sinal = None
aguardando_resultado = False

async def encaminhar_sinal(update: Update, context: ContextTypes.DEFAULT_TYPE):
    global ultimo_sinal, aguardando_resultado

    if update.effective_chat.id != SOURCE_CHAT_ID:
        return

    texto = update.message.text
    if not texto:
        return

    texto = texto.strip()

    if texto in mensagens_enviadas:
        return

    mensagens_enviadas.append(texto)
    if len(mensagens_enviadas) > 20:
        mensagens_enviadas.pop(0)

    texto_upper = texto.upper()

    if any(palavra in texto_upper for palavra in ["SINAL", "LOS", "WIN"]):
        if "SINAL" in texto_upper:
            ultimo_sinal = texto
            aguardando_resultado = True
            await context.bot.send_message(chat_id=TARGET_CHAT_ID, text=f"📡 SINAL DETECTADO:\n\n{texto}")
        elif aguardando_resultado and ("WIN" in texto_upper or "LOS" in texto_upper):
            await context.bot.send_message(chat_id=TARGET_CHAT_ID, text=f"📈 RESULTADO:\n\n{texto}")
            aguardando_resultado = False
            ultimo_sinal = None
        else:
            await context.bot.send_message(chat_id=TARGET_CHAT_ID, text=f"📡 MENSAGEM:\n\n{texto}")
    else:
        pass

if __name__ == "__main__":
    app = ApplicationBuilder().token(BOT_TOKEN).build()

    handler
