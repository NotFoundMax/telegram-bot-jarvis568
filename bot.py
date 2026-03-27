#!/usr/bin/env python3
"""
Jarvis568 - Bot de Telegram que genera imágenes
- Imágenes con IA (Stable Diffusion vía Hugging Face)
- Imágenes programáticas (memes, gráficos, etc.)
"""

import os
import io
import logging
from datetime import datetime

import requests
from PIL import Image, ImageDraw, ImageFont
from dotenv import load_dotenv

from telegram import Update
from telegram.ext import (
    Application,
    CommandHandler,
    MessageHandler,
    ContextTypes,
    filters,
)

# Cargar variables de entorno
load_dotenv()

# Configurar logging
logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO,
)
logger = logging.getLogger(__name__)

# Tokens
TELEGRAM_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
HF_TOKEN = os.getenv("HUGGINGFACE_TOKEN")


def generar_imagen_ia(prompt: str) -> bytes | None:
    """
    Genera una imagen usando Stable Diffusion en Hugging Face (gratis).
    """
    if not HF_TOKEN:
        logger.warning("No hay token de Hugging Face configurado")
        return None

    url = "https://router.huggingface.co/hf-inference/models/stabilityai/stable-diffusion-xl-base-1.0"
    headers = {"Authorization": f"Bearer {HF_TOKEN}"}
    payload = {"inputs": prompt}

    try:
        response = requests.post(url, headers=headers, json=payload, timeout=60)
        response.raise_for_status()
        return response.content
    except requests.exceptions.RequestException as e:
        logger.error(f"Error al generar imagen con IA: {e}")
        return None


def generar_meme(texto_superior: str, texto_inferior: str = "") -> io.BytesIO:
    """
    Genera un meme simple con texto.
    """
    img = Image.new("RGB", (400, 300), color=(70, 130, 180))
    draw = ImageDraw.Draw(img)

    try:
        font = ImageFont.truetype("arial.ttf", 24)
    except IOError:
        font = ImageFont.load_default()

    draw.text((200, 30), texto_superior, fill="white", font=font, anchor="mm")
    if texto_inferior:
        draw.text((200, 270), texto_inferior, fill="white", font=font, anchor="mm")

    buffer = io.BytesIO()
    img.save(buffer, format="PNG")
    buffer.seek(0)
    return buffer


def generar_grafico_simple(datos: list[int]) -> io.BytesIO:
    """
    Genera un gráfico de barras simple.
    """
    img = Image.new("RGB", (400, 300), color="white")
    draw = ImageDraw.Draw(img)

    max_valor = max(datos) if datos else 1
    barra_ancho = 30
    espacio = 10
    inicio_x = 50

    for i, valor in enumerate(datos):
        x = inicio_x + i * (barra_ancho + espacio)
        altura = int((valor / max_valor) * 200)
        draw.rectangle(
            [x, 250 - altura, x + barra_ancho, 250],
            fill=(52, 152, 219),
            outline=(41, 128, 185),
        )

    draw.rectangle([40, 245, 360, 255], fill="black")
    draw.rectangle([45, 40, 55, 250], fill="black")

    buffer = io.BytesIO()
    img.save(buffer, format="PNG")
    buffer.seek(0)
    return buffer


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Comando /start"""
    await update.message.reply_text(
        "¡Hola! Soy Jarvis568 🤖\n\n"
        "Puedo generar imágenes de dos formas:\n\n"
        "1. */ia <descripción>* - Genera imagen con IA\n"
        "2. */meme <texto arriba> | <texto abajo>* - Crea un meme\n"
        "3. */grafico <num1,num2,num3...>* - Gráfico de barras\n"
        "4. */ayuda* - Ver todos los comandos"
    )


async def ayuda(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Comando /ayuda"""
    await update.message.reply_text(
        "📚 **Comandos disponibles**:\n\n"
        "/ia <texto> - Genera imagen con IA (Stable Diffusion)\n"
        "/meme <arriba> | <abajo> - Crea un meme\n"
        "/grafico 10,20,30,40 - Gráfico de barras\n"
        "/start - Mensaje de bienvenida\n"
        "/ayuda - Esta ayuda"
    )


async def generar_ia(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Comando /ia - Genera imagen con IA"""
    if not context.args:
        await update.message.reply_text(
            "Uso: /ia <descripción de la imagen>\nEj: /ia un gato en el espacio"
        )
        return

    prompt = " ".join(context.args)
    mensaje = await update.message.reply_text(f"🎨 Generando imagen: '{prompt}'...")

    imagen_bytes = generar_imagen_ia(prompt)

    if imagen_bytes:
        await mensaje.delete()
        await update.message.reply_photo(photo=imagen_bytes)
    else:
        await mensaje.edit_text(
            "❌ No pude generar la imagen.\n\n"
            "Posibles causas:\n"
            "• El servidor de Hugging Face está ocupado\n"
            "• El modelo no está disponible temporalmente\n"
            "• Tu token no es válido\n\n"
            "Intenta de nuevo en unos minutos."
        )


async def generar_meme_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Comando /meme - Crea un meme"""
    if not context.args:
        await update.message.reply_text(
            "Uso: /meme <texto arriba> | <texto abajo>\nEj: /meme Cuando funciona | No sé por qué"
        )
        return

    texto = " ".join(context.args)
    partes = texto.split("|")

    arriba = partes[0].strip() if partes else ""
    abajo = partes[1].strip() if len(partes) > 1 else ""

    meme_bytes = generar_meme(arriba, abajo)

    await update.message.reply_photo(photo=meme_bytes, caption=f"{arriba} {abajo}")


async def generar_grafico_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Comando /grafico - Crea gráfico de barras"""
    if not context.args:
        await update.message.reply_text(
            "Uso: /grafico 10,20,30,40,50\n"
            "Envía números separados por coma para crear un gráfico"
        )
        return

    try:
        datos = [int(x.strip()) for x in context.args[0].split(",")]
        if len(datos) > 10:
            await update.message.reply_text("Máximo 10 valores por gráfico 📊")
            return

        grafico_bytes = generar_grafico_simple(datos)
        await update.message.reply_photo(
            photo=grafico_bytes, caption=f"Datos: {', '.join(map(str, datos))}"
        )
    except ValueError:
        await update.message.reply_text("❌ Envía solo números separados por coma")


async def manejar_mensaje(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Maneja mensajes de texto"""
    texto = update.message.text.lower()

    if "hola" in texto or "buenas" in texto:
        await update.message.reply_text("¡Hola! ¿Qué imagen quieres crear hoy? 🎨")
    elif "gracias" in texto:
        await update.message.reply_text("¡De nada! 🤖✨")


async def error_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Maneja errores"""
    logger.error(f"Error: {context.error}")
    if update and update.message:
        await update.message.reply_text(
            "❌ Ocurrió un error. Intenta de nuevo o usa /ayuda."
        )


def main():
    """Inicializa y ejecuta el bot"""
    if not TELEGRAM_TOKEN:
        print(
            "❌ Error: No se encontró TELEGRAM_BOT_TOKEN\n"
            "1. Copia .env.example a .env\n"
            "2. Agrega tu token de @BotFather\n"
            "3. Ejecuta el bot de nuevo"
        )
        return

    app = Application.builder().token(TELEGRAM_TOKEN).build()

    # Handlers
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("ayuda", ayuda))
    app.add_handler(CommandHandler("ia", generar_ia))
    app.add_handler(CommandHandler("meme", generar_meme_cmd))
    app.add_handler(CommandHandler("grafico", generar_grafico_cmd))
    app.add_handler(
        MessageHandler(filters.TEXT & ~filters.COMMAND, manejar_mensaje)
    )

    # Error handler
    app.add_error_handler(error_handler)

    print("[BOT] Jarvis568 iniciado. Presiona Ctrl+C para detener.")
    app.run_polling(allowed_updates=Update.ALL_TYPES)


if __name__ == "__main__":
    main()
