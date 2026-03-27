# Jarvis568 - Bot de Telegram para generar imágenes

Bot de Telegram que puede generar imágenes usando IA (gratis) y crear imágenes programáticas.

## Características

- 🎨 **Imágenes con IA**: Usa Stable Diffusion vía Hugging Face (gratis)
- 😂 **Memes**: Crea memes con texto superior e inferior
- 📊 **Gráficos**: Genera gráficos de barras simples
- 💬 **Respuestas automáticas**: Responde a saludos

## Configuración

### 1. Instalar dependencias

```bash
pip install -r requirements.txt
```

### 2. Configurar variables de entorno

Copia el archivo de ejemplo y agrega tus tokens:

```bash
cp .env.example .env
```

Edita `.env` con:

- `TELEGRAM_BOT_TOKEN`: Tu token de @BotFather
- `HUGGINGFACE_TOKEN`: Token de Hugging Face (opcional, para IA)

### 3. Obtener los tokens

#### Telegram Bot Token
1. Abre Telegram y busca @BotFather
2. Envía `/newbot` o selecciona tu bot existente
3. Copia el token que te da

#### Hugging Face Token (para IA gratis)
1. Ve a https://huggingface.co/settings/tokens
2. Crea una cuenta gratis si no tienes
3. Genera un token (tipo "Read")
4. Copia el token

## Uso

Ejecuta el bot:

```bash
python bot.py
```

### Comandos en Telegram

| Comando | Descripción |
|---------|-------------|
| `/start` | Mensaje de bienvenida |
| `/ia <texto>` | Genera imagen con IA |
| `/meme <arriba> \| <abajo>` | Crea un meme |
| `/grafico 10,20,30` | Gráfico de barras |
| `/ayuda` | Lista de comandos |

### Ejemplos

```
/ia un gato astronauta en el espacio
/meme Cuando el código funciona | No sé por qué
/grafico 5,10,15,20,25
```

## Estructura

```
telegram-bot/
├── bot.py              # Código principal del bot
├── requirements.txt    # Dependencias de Python
├── .env                # Variables de entorno (no versionar)
├── .env.example        # Ejemplo de variables
└── README.md           # Este archivo
```

## Notas

- La generación con IA puede tardar 10-30 segundos
- Hugging Face tiene límites de uso gratis (~30-100 imágenes/día)
- Sin token de Hugging Face, solo funcionarán meme y gráfico
