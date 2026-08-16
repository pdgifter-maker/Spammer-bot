import logging
import asyncio
import random
import json
import os
import httpx
from telegram import Update
from telegram.ext import Application, ContextTypes, MessageHandler, filters
from telegram.error import BadRequest

# Compatibility fix for httpx Timeout error
if not hasattr(httpx.Timeout, 'connect'):
    httpx.Timeout.connect = None

# @BotFather se mile hue tokens
BOT_TOKENS = [
    "8979555047:AAH_f8_jwaXoBvpBWv36-bptm_ki4Lr9VQ4",
    "8970576748:AAFXfsiOgQv0-8iv91HySwiOHYC6LRmpIv4",
    "8746711941:AAEN5E4g5J9_m3Mm200CqD8fOBLKE41nh9E",
    "8764243973:AAEjGY8cXJ6piCS0eKMI9fX7jUntJ_8I4Fg",
    "8158513581:AAHsb48fquWdheXG3MffDn0jainjmNuJJFQ",
    "8991103704:AAERFO7maRZfq2KN-VY7d5V7OQcloyzsTE8",
    "8388370924:AAEgUjrkcYpwbL7qKQGMm5Ttd3r5x5JugHU",
    "8947930087:AAGfKb5LOAGI89dFFlbaDOw93Ohl07ygQBA",
    "8690603432:AAFiySyuErCDuunZ58My2n6Gz5K9s-cYHbs",
    "8698711082:AAHV-75kDqI9sMMxpGe1ynvwhzbP3iyECl8"
    
]

# 👑 GODFATHER USER ID
OWNER_ID = 8474226561

HELP_VIDEO = "BAACAgEAAxkBAAMPal4KXcQnp0BCtmKhEROnEv55hjQAApwLAAKjhPFGL7iSIAABdTjVPQQ"

# Protected Usernames (Mute/Ban se immune)
PROTECTED_USERNAMES = ["fsociety_venom07", "fsociety_akaza07", "fsociety_zodiac07"]

DB_FILE = "sudo_users.json"
sudo_users = set()

# Naye Database Files
STICKER_DB = "stickers.json"
PHOTO_DB = "photos.json"

sticker_list = []
photo_list = []

# Database load karne ke liye
def load_media_databases():
    global sticker_list, photo_list
    if os.path.exists(STICKER_DB):
        try:
            with open(STICKER_DB, "r") as f: sticker_list = json.load(f)
        except Exception: sticker_list = []
        
    if os.path.exists(PHOTO_DB):
        try:
            with open(PHOTO_DB, "r") as f: photo_list = json.load(f)
        except Exception: photo_list = []

def save_stickers():
    try:
        with open(STICKER_DB, "w") as f: json.dump(sticker_list, f)
    except Exception: pass

def save_photos():
    try:
        with open(PHOTO_DB, "w") as f: json.dump(photo_list, f)
    except Exception: pass

load_media_databases()

# Async Flags
sraid_running = {}
picraid_running = {}

def load_sudo_users():
    global sudo_users
    if os.path.exists(DB_FILE):
        try:
            with open(DB_FILE, "r") as f:
                data = json.load(f)
                sudo_users = set(data)
                print(f"🔥 Database se {len(sudo_users)} users load ho gaye!")
        except Exception:
            sudo_users = set()

def save_sudo_users():
    try:
        with open(DB_FILE, "w") as f:
            json.dump(list(sudo_users), f)
    except Exception as e:
        print(f"Error saving database: {e}")

load_sudo_users()

def has_access(update: Update) -> bool:
    if not update.message or not update.message.from_user:
        return False
    user = update.message.from_user
    return user.id == OWNER_ID or user.id in sudo_users

async def is_user_admin(chat_id, user_id, context):
    try:
        member = await context.bot.get_chat_member(chat_id=chat_id, user_id=user_id)
        return member.status in ["administrator", "creator"]
    except Exception:
        return False

# Global Variables[cite: 1]
hehe_running = {}
gc_running = {}
abbol_running = {}
venom_running = {}
rr_target_users = {}

gc_names = [
    " {name} 𝙎𝙐𝘼𝙍 𝙆𝙀 𝙋𝙄𝙇𝙇𝙀 𝙏𝙀𝙍𝙄 𝙈𝘼𝘼𝙆𝙄 𝘾𝙃𝙐𝙏𝙃 𝙈𝙀 𝙎𝙐𝘼𝙍 𝙆𝘼 𝙇𝙊𝙐𝘿𝘼 𝙊𝙍 𝙏𝙀𝙍𝙄 𝘽𝙀𝙃𝙀𝙉 𝙆𝙄 𝘾𝙃𝙐𝙏𝙃 𝙈𝙀 𝙈𝙀𝙍𝘼 𝙇𝙊𝘿𝘼",
    " {name} 𝘾𝙃𝘼𝙇 𝘾𝙃𝘼𝙇 𝘼𝙋𝙉𝙄 𝙈𝘼𝘼𝙆𝙄 𝘾𝙃𝙐𝘾𝙃𝙄𝙔𝘼 𝘿𝙄𝙆𝘼",
    " {name} 𝙃𝘼𝙃𝘼𝙃𝘼𝙃𝘼 𝘽𝘼𝘾𝙃𝙃𝙀 𝙏𝙀𝙍𝙄 𝙈𝘼𝘼𝘼𝙆𝙊 𝘾𝙃𝙊𝘿 𝘿𝙄𝘼 𝙉𝘼𝙉𝙂𝘼 𝙆𝘼𝙍𝙆𝙀",
    " {name} 𝙏𝙀𝙍𝙄 𝙂𝙁 𝙃𝙀 𝘽𝘼𝘿𝙄 𝙎𝙀𝙓𝙔 𝙐𝙎𝙆𝙊 𝙋𝙄𝙇𝘼𝙆𝙀 𝘾𝙃𝙊𝙊𝘿𝙀𝙉𝙂𝙀 𝙋𝙀𝙋𝙎𝙄",
    " {name} 2 𝙍𝙐𝙋𝘼𝙔 𝙆𝙄 𝙋𝙀𝙋𝙎𝙄 𝙏𝙀𝙍𝙄 𝙈𝙐𝙈𝙈𝙔 𝙎𝘼𝘽𝙎𝙀 𝙎𝙀𝙓𝙔 💋💦",
    " {name} 𝙏𝙀𝙍𝙄 𝙈𝘼𝘼𝙆𝙊 𝘾𝙃𝙀𝙀𝙈𝙎 𝙎𝙀 𝘾𝙃𝙐𝘿𝙒𝘼𝙑𝙐𝙉𝙂𝘼 𝙈𝘼𝘿𝙀𝙍𝘾𝙃𝙊𝙊𝘿 𝙆𝙀 𝙋𝙄𝙇𝙇𝙀 💦🤣",
    " {name} 𝙏𝙀𝙍𝙄 𝘽𝙀𝙃𝙀𝙉 𝙆𝙄 𝘾𝙃𝙐𝙏𝙃 𝙈𝙀 𝙈𝙐𝙏𝙃𝙆𝙀 𝙁𝘼𝙍𝘼𝙍 𝙃𝙊𝙅𝘼𝙑𝙐𝙉𝙂𝘼 𝙃𝙐𝙄 𝙃𝙐𝙄 𝙃𝙐𝙄",
    " {name} 𝙎𝙋𝙀𝙀𝘿 𝙇𝘼𝘼𝘼 𝙏𝙀𝙍𝙄 𝘽𝙀𝙃𝙀𝙉 𝘾𝙃𝙊𝘿𝙐 𝙍𝘼𝙉𝘿𝙄𝙆𝙀 𝙋𝙄𝙇𝙇𝙀 💋💦🤣",
    " {name} 𝘼𝙍𝙀 𝙍𝙀 𝙈𝙀𝙍𝙀 𝘽𝙀𝙏𝙀 𝙆𝙔𝙊𝙐𝙉 𝙎𝙋𝙀𝙀𝘿 𝙋𝘼𝙆𝘼𝘿 𝙉𝘼 𝙋𝘼𝘼𝘼 𝙍𝘼𝙃𝘼 𝘼𝙋𝙉𝙀 𝘽𝘼𝘼𝙋 𝙆𝘼 𝙃𝘼𝙃𝘼𝙃🤣🤣",
    " {name} 𝙎𝙐𝙉 𝙎𝙐𝙉 𝙎𝙐𝘼𝙍 𝙆𝙀 𝙋𝙄𝙇𝙇𝙀 𝙅𝙃𝘼𝙉𝙏𝙊 𝙆𝙀 𝙎𝙊𝙐𝘿𝘼𝙂𝘼𝙍 𝘼𝙋𝙉𝙄 𝙈𝙐𝙈𝙈𝙔 𝙆𝙄 𝙉𝙐𝘿𝙀𝙎 𝘽𝙃𝙀𝙅",
    " {name} 𝘼𝘽𝙀 𝙎𝙐𝙉 𝙇𝙊𝘿𝙀 𝙏𝙀𝙍𝙄 𝘽𝙀𝙃𝙀𝙉 𝙆𝘼 𝘽𝙃𝙊𝙎𝘿𝘼 𝙁𝘼𝘼𝘿 𝘿𝙐𝙉𝙂𝘼",
    " {name} 𝙏𝙀𝙍𝙄 𝙈𝘼𝘼𝙆𝙊 𝙆𝙃𝙐𝙇𝙀 𝘽𝘼𝙅𝘼𝙍 𝙈𝙀 𝘾𝙃𝙊𝘿 𝘿𝘼𝙇𝘼 🤣🤣💋"
]

abbol_lines = [
    " {name} 𝙎𝙐𝘼𝙍 𝙆𝙀 𝙋𝙄𝙇𝙇𝙀 𝙏𝙀𝙍𝙄 𝙈𝘼𝘼𝙆𝙊 𝙎𝘼𝘿𝘼𝙆 𝙋𝙍 𝙇𝙄𝙏𝘼𝙆𝙀 𝘾𝙃𝙊𝘿 𝘿𝙐𝙉𝙂𝘼 😂😆🤤",
    "𝘼𝘽𝙀 {name} 𝙏𝙀𝙍𝙄 𝙈𝘼𝘼𝙆𝘼 𝘽𝙃𝙊𝙎𝘿𝘼 𝙈𝘼𝘿𝙀𝙍𝘾𝙃𝙊𝙊𝘿 𝙆𝙍 𝙋𝙄𝙇𝙇𝙀 𝙋𝘼𝙋𝘼 𝙎𝙀 𝙇𝘼𝘿𝙀𝙂𝘼 𝙏𝙐 😼😂🤤",
    "𝙂𝘼𝙇𝙄 𝙂𝘼𝙇𝙄 M𝙀 𝙎𝙃𝙊𝙍 𝙃𝙀 {name} 𝙏𝙀𝙍𝙄 𝙈𝘼𝘼 𝙍𝘼𝙉𝘿𝙄 𝘾𝙃𝙊𝙍 𝙃𝙀 💋💋💦",
    "𝘼𝘽𝙀 𝙏𝙀𝙍𝙄 𝘽𝙀𝙃𝙀𝙉 𝙆𝙊 𝘾𝙃𝙊𝘿𝙐 {name} 𝙍𝘼𝙉𝘿𝙄𝙆𝙀 𝙋𝙄𝙇𝙇𝙀 𝙆𝙐𝙏𝙏𝙀 𝙆𝙀 𝘾𝙃𝙊𝘿𝙀 😂👻🔥",
    " {name} 𝙏𝙀𝙍𝙄 𝙈𝘼𝘼𝙆𝙊 𝘼𝙄𝙎𝙀 𝘾𝙃𝙊𝘿𝘼 𝘼𝙄𝙎𝙀 𝘾𝙃𝙊𝘿𝘼 𝙏𝙀𝙍𝙄 𝙈𝘼𝘼𝘼 𝘽𝙀𝘿 𝙋𝙀𝙃𝙄 𝙈𝙐𝙏𝙃 𝘿𝙄𝘼 💦💦💦💦",
    "𝙏𝙀𝙍𝙄 𝘽𝙀𝙃𝙀𝙉 𝙆𝙀 𝘽𝙃𝙊𝙎𝘿𝙀 𝙈𝙀 𝘼𝘼𝘼𝙂 𝙇𝘼𝙂𝘼𝘿𝙄𝘼 {name} 𝙈𝙀𝙍𝘼 𝙈𝙊𝙏𝘼 𝙇𝙐𝙉𝘿 𝘿𝘼𝙇𝙆𝙀 🔥🔥💦😆😆",
    " {name} 𝙍𝘼𝙉𝘿𝙄𝙆𝙀 𝘽𝘼𝘾𝙃𝙃𝙀 𝙏𝙀𝙍𝙄 𝙈𝘼𝘼𝙆𝙊 𝘾𝙃𝙊𝘿𝙐 𝘾𝙃𝘼𝙇 𝙉𝙄𝙆𝘼𝙇",
    "𝙆𝙄𝙏𝙉𝘼 𝘾𝙃𝙊𝘿𝙐 𝙏𝙀𝙍𝙄 𝙍𝘼𝙉𝘿𝙄 𝙈𝘼𝘼𝙆𝙄 𝘾𝙃𝙐𝙏𝙃 {name} 𝘼𝘽𝘽 𝘼𝙋𝙉𝙄 𝘽𝙀𝙃𝙀𝙉 𝙆𝙊 𝘽𝙃𝙀𝙅 😆👻🤤",
    "𝙏𝙀𝙍𝙄 𝘽𝙀𝙃𝙀𝙉 𝙆𝙊𝙏𝙊 𝘾𝙃𝙊𝘿 𝘾𝙃𝙊𝘿𝙆𝙀 𝙋𝙐𝙍𝘼 𝙁𝘼𝘼𝘿 𝘿𝙄𝘼 𝘾𝙃𝙐𝙏𝙃 𝘼𝘽𝘽 𝙏𝙀𝙍𝙄 𝙂𝙁 𝙆𝙊 𝘽𝙃𝙀𝙅 😆💦🤤",
    "𝙏𝙀𝙍𝙄 𝙂𝙁 𝙆𝙊 𝙀𝙏𝙉𝘼 𝘾𝙃𝙊𝘿𝘼 {name} 𝘽𝙀𝙃𝙀𝙉 𝙆𝙀 𝙇𝙊𝘿𝙀 𝙏𝙀𝙍𝙄 𝙂𝙁 𝙏𝙊 𝙈𝙀𝙍𝙄 𝙍𝘼𝙉𝘿𝙄 𝘽𝘼𝙉𝙂𝘼𝙔𝙄 𝘼𝘽𝘽 𝘾𝙃𝘼𝙇 𝙏𝙀𝙍𝙄 𝙈𝘼𝘼𝙆𝙊 𝘾𝙃𝙊𝘿𝙏𝘼 𝙁𝙄𝙍𝙎𝙀 ♥️💦😆😆😆😆",
    " {name} 𝙃𝘼𝙍𝙄 𝙃𝘼𝙍𝙄 𝙂𝙃𝘼𝘼𝙎 𝙈𝙀 𝙅𝙃𝙊𝙋𝘿𝘼 𝙏𝙀𝙍𝙄 𝙈𝘼𝘼𝙆𝘼 𝘽𝙃𝙊𝙎𝘿𝘼 🤣🤣💋💦",
    "𝘾𝙃𝘼𝙇 𝙏𝙀𝙍𝙀 𝘽𝘼𝘼𝙋 𝙆𝙊 𝘽𝙃𝙀𝙅 {name} 𝙏𝙀𝙍𝘼 𝘽𝘼𝙎𝙆𝘼 𝙉𝙃𝙄 𝙃𝙀 𝙋𝘼𝙋𝘼 𝙎𝙀 𝙇𝘼𝘿𝙀𝙂𝘼 𝙏𝙐",
    " {name} 𝙏𝙀𝙍𝙄 𝘽𝙀𝙃𝙀𝙉 𝙆𝙄 𝘾𝙃𝙐𝙏𝙃 𝙈𝙀 𝘽𝙊𝙈𝘽 𝘿𝘼𝙇𝙆𝙀 𝙐𝘿𝘼 𝘿𝙐𝙉𝙂𝘼 𝙈𝘼𝘼𝙆𝙀 𝙇𝘼𝙒𝘿𝙀",
    " {name} 𝙏𝙀𝙍𝙄 𝙈𝘼𝘼𝙆𝙊 𝙏𝙍𝘼𝙄𝙉 𝙈𝙀 𝙇𝙀𝙅𝘼𝙆𝙀 𝙏𝙊𝙋 𝘽𝙀𝘿 𝙋𝙀 𝙇𝙄𝙏𝘼𝙆𝙀 𝘾𝙃𝙊𝘿 𝘿𝙐𝙉𝙂𝘼 𝙎𝙐𝘼𝙍 𝙆𝙀 𝙋𝙄𝙇𝙇𝙀 🤣🤣💋💋",
    " {name} 𝙏𝙀𝙍𝙄 𝙈𝘼𝘼𝘼𝙆𝙀 𝙉𝙐𝘿𝙀𝙎 𝙂𝙊𝙊𝙂𝙇𝙀 𝙋𝙀 𝙐𝙋𝙇𝙊𝘼𝘿 𝙆𝘼𝙍𝘿𝙐𝙉𝙂𝘼 𝘽𝙀𝙃𝙀𝙉 𝙆𝙀 𝙇𝘼𝙀𝙒𝘿𝙀 👻🔥",
    " {name} 𝙏𝙀𝙍𝙄 𝙈𝘼𝘼𝘼𝙆𝙀 𝙉𝙐𝘿𝙀𝙎 𝙂𝙊𝙊𝙂𝙇𝙀 𝙋𝙀 𝙐𝙋𝙇𝙊𝘼𝘿 𝙆𝘼𝙍𝘿𝙐𝙉𝙂𝘼 𝘽𝙀𝙃𝙀𝙉 𝙆𝙀 𝙇𝘼𝙀𝙒𝘿𝙀 👻🔥",
    " {name} 𝙏𝙀𝙍𝙄 𝘽𝙀𝙃𝙀𝙉 𝙆𝙊 𝘾𝙃𝙊𝘿 𝘾𝙃𝙊𝘿𝙆𝙀 𝙑𝙄𝘿𝙀𝙊 𝘽𝘼𝙉𝘼𝙆𝙀 𝙓𝙉𝙓𝙓.𝘾𝙊𝙈 𝙋𝙀 𝙉𝙀𝙀𝙇𝘼𝙈 𝙆𝘼𝙍𝘿𝙐𝙉𝙂𝘼 𝙆𝙐𝙏𝙏𝙀 𝙆𝙀 𝙋𝙄𝙇𝙇𝙀 💦💋",
    " {name} 𝙏𝙀𝙍𝙄 𝙈𝘼𝘼𝘼𝙆𝙄 𝘾𝙃𝙐𝘿𝘼𝙄 𝙆𝙊 𝙋𝙊𝙍𝙉𝙃𝙐𝘽.𝘾𝙊𝙈 𝙋𝙀 𝙐𝙋𝙇𝙊𝘼𝘿 𝙆𝘼𝙍𝘿𝙐𝙉𝙂𝘼 𝙎𝙐𝘼𝙍 𝙆𝙀 𝘾𝙃𝙊𝘿𝙀 🤣💋💦",
    "𝘼𝘽𝙀 𝙏𝙀𝙍𝙄 𝘽𝙀𝙃𝙀𝙉 𝙆𝙊 𝘾𝙃𝙊𝘿𝙐 𝙍𝘼𝙉𝘿𝙄𝙆𝙀 𝘽𝘼𝘾𝙃𝙃𝙀 {name} 𝙏𝙀𝙍𝙀𝙆𝙊 𝘾𝙃𝘼𝙆𝙆𝙊 𝙎𝙀 𝙋𝙄𝙇𝙒𝘼𝙑𝙐𝙉𝙂𝘼 𝙍𝘼𝙉𝘿𝙄𝙆𝙀 𝘽𝘼𝘾𝙃𝙃𝙀 🤣🤣",
    " {name} 𝙏𝙀𝙍𝙄 𝙈𝘼𝘼𝙆𝙄 𝘾𝙃𝙐𝙏𝙃 𝙁𝘼𝘼𝘿𝙆𝙀 𝙍𝘼𝙆𝘿𝙄𝘼 𝙈𝘼𝘼𝙆𝙀 𝙇𝙊𝘿𝙀 𝙅𝘼𝘼 𝘼𝘽𝘽 𝙎𝙄𝙇𝙒𝘼𝙇𝙀 👄👄"
]

apps = []

def check_prefix(update: Update, command: str) -> bool:
    if update.message and update.message.text:
        return update.message.text.split()[0].lower() == f"-{command}"
    return False

# --- EXPANDED MANAGEMENT COMMANDS ---

async def mute_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not check_prefix(update, "mute"): return
    if not has_access(update): return
    chat_id = update.message.chat_id
    
    if not update.message.reply_to_message:
        await update.message.reply_text("❌ Kisi ke reply me `-mute` likho!")
        return
        
    target_user = update.message.reply_to_message.from_user
    if target_user.username in PROTECTED_USERNAMES:
        await update.message.reply_text("🚨 **Baap ko mute karega? Access Denied! Yeh IDs Protected hain.**")
        return
        
    try:
        await context.bot.restrict_chat_member(
            chat_id=chat_id,
            user_id=target_user.id,
            permissions={"can_send_messages": False}
        )
        await update.message.reply_text(f"🔇 {target_user.first_name} ko successfully khamosh kar diya gaya!")
    except Exception as e:
        await update.message.reply_text(f"Error: {e}")

async def unmute_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not check_prefix(update, "unmute"): return
    if not has_access(update): return
    chat_id = update.message.chat_id
    
    if not update.message.reply_to_message:
        await update.message.reply_text("❌ Kisi ke reply me `-unmute` likho!")
        return
        
    target_user = update.message.reply_to_message.from_user
    try:
        await context.bot.restrict_chat_member(
            chat_id=chat_id,
            user_id=target_user.id,
            permissions={"can_send_messages": True, "can_send_audios": True, "can_send_documents": True, "can_send_photos": True, "can_send_videos": True, "can_send_video_notes": True, "can_send_voice_notes": True, "can_send_polls": True, "can_send_other_messages": True, "can_add_web_page_previews": True}
        )
        await update.message.reply_text(f"🔊 {target_user.first_name} ab bol sakta hai.")
    except Exception as e:
        await update.message.reply_text(f"Error: {e}")

async def gmute_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not check_prefix(update, "gmute"): return
    if not has_access(update): return
    chat_id = update.message.chat_id
    
    try:
        await context.bot.set_chat_permissions(
            chat_id=chat_id,
            permissions={"can_send_messages": False}
        )
        await update.message.reply_text("🔒 **POORA GC MUTE HO GAYA!** (Protected IDs and Admins are immune)")
    except Exception as e:
        await update.message.reply_text(f"Error: {e}")

async def sgmute_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not check_prefix(update, "sgmute"): return
    if not has_access(update): return
    chat_id = update.message.chat_id
    
    try:
        await context.bot.set_chat_permissions(
            chat_id=chat_id,
            permissions={
                "can_send_messages": True,
                "can_send_audios": True,
                "can_send_documents": True,
                "can_send_photos": True,
                "can_send_videos": True,
                "can_send_video_notes": True,
                "can_send_voice_notes": True,
                "can_send_polls": True,
                "can_send_other_messages": True,
                "can_add_web_page_previews": True
            }
        )
        await update.message.reply_text("🔓 **POORA GC UNMUTE HO GAYA!** Sabhi ab baatein kar sakte hain.")
    except Exception as e:
        await update.message.reply_text(f"Error: {e}")

async def ban_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not check_prefix(update, "ban"): return
    if not has_access(update): return
    chat_id = update.message.chat_id
    
    if not await is_user_admin(chat_id, update.message.from_user.id, context):
        await update.message.reply_text("❌ Yeh command use karne ke liye aapka GC Admin hona zaroori hai!")
        return

    if not update.message.reply_to_message:
        await update.message.reply_text("❌ Kisi ke reply me `-ban` likho!")
        return
        
    target_user = update.message.reply_to_message.from_user
    if target_user.username in PROTECTED_USERNAMES:
        await update.message.reply_text("🚨 **Aukaat me! Is ID ko ban karne ka power kisi ke paas nahi hai.**")
        return
        
    if await is_user_admin(chat_id, target_user.id, context):
        await update.message.reply_text("❌ **Ek Admin dusre Admin ko BAN nahi kar sakta!** (Mute kar sakte ho)")
        return
        
    try:
        await context.bot.ban_chat_member(chat_id=chat_id, user_id=target_user.id)
        await update.message.reply_text(f"⚡ 🥊 {target_user.first_name} ko group se laat maar kar nikal diya!")
    except Exception as e:
        await update.message.reply_text(f"Error: {e}")

async def unban_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not check_prefix(update, "unban"): return
    if not has_access(update): return
    chat_id = update.message.chat_id
    
    if not await is_user_admin(chat_id, update.message.from_user.id, context):
        return

    if not update.message.reply_to_message:
        await update.message.reply_text("❌ Kisi ke reply me `-unban` likho!")
        return
    target_user = update.message.reply_to_message.from_user
    try:
        await context.bot.unban_chat_member(chat_id=chat_id, user_id=target_user.id)
        await update.message.reply_text(f"✅ {target_user.first_name} unban ho gaya.")
    except Exception as e:
        await update.message.reply_text(f"Error: {e}")

async def purge_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not check_prefix(update, "purge"): return
    if not has_access(update): return
    chat_id = update.message.chat_id
    
    if not await is_user_admin(chat_id, update.message.from_user.id, context):
        return
        
    args = context.args
    if update.message.reply_to_message:
        start_id = update.message.reply_to_message.message_id
        end_id = update.message.message_id
        for msg_id in range(start_id, end_id + 1):
            try: await context.bot.delete_message(chat_id=chat_id, message_id=msg_id)
            except Exception: pass
    elif args and args[0].isdigit():
        count = int(args[0])
        current_id = update.message.message_id
        for i in range(count + 1):
            try: await context.bot.delete_message(chat_id=chat_id, message_id=current_id - i)
            except Exception: pass

async def purgebot_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not check_prefix(update, "purgebot"): return
    if not has_access(update): return
    chat_id = update.message.chat_id
    
    current_id = update.message.message_id
    bot_id = context.bot.id
    deleted = 0
    for i in range(100): 
        try:
            # Note: regular delete attempt if we can track it, or just scan range
            await context.bot.delete_message(chat_id=chat_id, message_id=current_id - i)
        except Exception:
            pass
    await update.message.reply_text("🗑️ **Bot ke messages saaf kar diye gaye!**")

async def promote_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not check_prefix(update, "promote"): return
    chat_id = update.message.chat_id
    if not await is_user_admin(chat_id, update.message.from_user.id, context) and update.message.from_user.id != OWNER_ID:
        return
        
    if not update.message.reply_to_message: return
    target_user = update.message.reply_to_message.from_user
    try:
        await context.bot.promote_chat_member(
            chat_id=chat_id,
            user_id=target_user.id,
            can_change_info=True, can_post_messages=True, can_edit_messages=True,
            can_delete_messages=True, can_invite_users=True, can_restrict_members=True,
            can_pin_messages=True, can_promote_members=False
        )
        await update.message.reply_text(f"👑 {target_user.first_name} ab is gaddi ka naya Admin hai!")
    except BadRequest as e:
        if "CHATS_ADMIN_PUBLIC_TOO_MUCH" in str(e) or "ADMINS_TOO_MUCH" in str(e):
            await update.message.reply_text("⚠️ 🚫 **ERROR: GHUSNE KI JAGAH NAHI HAI! Group ki Admin list full bhari padi hai! Kisi ko nikalo pehle.**")
        else:
            await update.message.reply_text(f"❌ Failed: {e}")

# ==================== VOICE RAID COMMANDS ====================

# Voice Database
VOICE_DB = "voices.json"
voice_list = []

def load_voices():
    global voice_list
    if os.path.exists(VOICE_DB):
        try:
            with open(VOICE_DB, "r") as f:
                voice_list = json.load(f)
        except Exception:
            voice_list = []

def save_voices():
    try:
        with open(VOICE_DB, "w") as f:
            json.dump(voice_list, f)
    except Exception:
        pass

load_voices()

async def vsave_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not check_prefix(update, "vsave"): return
    if not has_access(update): return
    reply = update.message.reply_to_message
    if not reply or not (reply.voice or reply.audio or reply.video_note):
        await update.message.reply_text("❌ Reply to a voice/audio/video note to save!")
        return
    file_id = reply.voice.file_id if reply.voice else reply.audio.file_id if reply.audio else reply.video_note.file_id
    if file_id not in voice_list:
        voice_list.append(file_id)
        save_voices()
        await update.message.reply_text(f"✅ Voice saved! Total: {len(voice_list)}")

async def vlist_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not check_prefix(update, "vlist"): return
    if not has_access(update): return
    await update.message.reply_text(f"🎵 Total Saved Voices: {len(voice_list)}")

async def vdel_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not check_prefix(update, "vdel"): return
    if not has_access(update): return
    reply = update.message.reply_to_message
    if not reply:
        await update.message.reply_text("❌ Reply to a voice to delete!")
        return
    file_id = reply.voice.file_id if reply.voice else reply.audio.file_id if reply.audio else reply.video_note.file_id
    if file_id in voice_list:
        voice_list.remove(file_id)
        save_voices()
        await update.message.reply_text("🗑️ Voice removed from database!")

async def vraid_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not check_prefix(update, "vraid"): return
    if not has_access(update): return
    if not voice_list:
        await update.message.reply_text("❌ No voices saved! Use -vsave first.")
        return
    
    parts = update.message.text.split(" ", 2)
    if len(parts) < 2:
        await update.message.reply_text("Usage: -vraid [count] [name]")
        return
    
    try:
        count = int(parts[1])
        name = parts[2] if len(parts) > 2 else "Target"
    except:
        count = 10
        name = "Target"
    
    chat_id = update.message.chat_id
    reply_id = update.message.reply_to_message.message_id if update.message.reply_to_message else None
    
    for _ in range(count):
        voice = random.choice(voice_list)
        tasks = [app.bot.send_voice(chat_id=chat_id, voice=voice, reply_to_message_id=reply_id) for app in apps]
        await asyncio.gather(*tasks, return_exceptions=True)
        await asyncio.sleep(0.1)

# ==================== CUSTOM RAID COMMANDS ====================

# Custom Lines Database
CUSTOM_DB = "custom_lines.json"
custom_lines = []

def load_custom_lines():
    global custom_lines
    if os.path.exists(CUSTOM_DB):
        try:
            with open(CUSTOM_DB, "r") as f:
                custom_lines = json.load(f)
        except Exception:
            custom_lines = []

def save_custom_lines():
    try:
        with open(CUSTOM_DB, "w") as f:
            json.dump(custom_lines, f)
    except Exception:
        pass

load_custom_lines()

async def cadd_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not check_prefix(update, "cadd"): return
    if not has_access(update): return
    
    parts = update.message.text.split(" ", 1)
    if len(parts) < 2:
        await update.message.reply_text("❌ Usage: -cadd [line to save]")
        return
    
    line = parts[1]
    custom_lines.append(line)
    save_custom_lines()
    await update.message.reply_text(f"✅ Line saved! Total: {len(custom_lines)}")

async def clist_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not check_prefix(update, "clist"): return
    if not has_access(update): return
    
    if not custom_lines:
        await update.message.reply_text("📝 No custom lines saved!")
        return
    
    msg = "📝 **SAVED CUSTOM LINES:**\n\n"
    for i, line in enumerate(custom_lines[:20], 1):
        msg += f"{i}. {line[:50]}...\n" if len(line) > 50 else f"{i}. {line}\n"
    await update.message.reply_text(msg, parse_mode="Markdown")

async def cdel_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not check_prefix(update, "cdel"): return
    if not has_access(update): return
    
    parts = update.message.text.split(" ", 1)
    if len(parts) < 2:
        await update.message.reply_text("❌ Usage: -cdel [line_number] or -cdel [full_line]")
        return
    
    try:
        # Try as index
        idx = int(parts[1]) - 1
        if 0 <= idx < len(custom_lines):
            removed = custom_lines.pop(idx)
            save_custom_lines()
            await update.message.reply_text(f"🗑️ Removed: {removed[:50]}...")
        else:
            await update.message.reply_text("❌ Invalid line number!")
    except ValueError:
        # Try as text match
        line = parts[1]
        if line in custom_lines:
            custom_lines.remove(line)
            save_custom_lines()
            await update.message.reply_text("🗑️ Line removed!")
        else:
            await update.message.reply_text("❌ Line not found!")

async def craid_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not check_prefix(update, "craid"): return
    if not has_access(update): return
    if not custom_lines:
        await update.message.reply_text("❌ No custom lines saved! Use -cadd first.")
        return
    
    parts = update.message.text.split(" ", 2)
    if len(parts) < 2:
        await update.message.reply_text("Usage: -craid [count] [target_name]")
        return
    
    try:
        count = int(parts[1])
        target = parts[2] if len(parts) > 2 else "😈"
    except:
        count = 10
        target = "😈"
    
    chat_id = update.message.chat_id
    reply_id = update.message.reply_to_message.message_id if update.message.reply_to_message else None
    
    for _ in range(count):
        line = random.choice(custom_lines)
        text = f"{line} {target}" if target else line
        tasks = [app.bot.send_message(chat_id=chat_id, text=text, reply_to_message_id=reply_id) for app in apps]
        await asyncio.gather(*tasks, return_exceptions=True)
        await asyncio.sleep(0.05)

async def slowspam_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not check_prefix(update, "slowspam"): return
    if not has_access(update): return
    
    parts = update.message.text.split(" ", 3)
    if len(parts) < 4:
        await update.message.reply_text("Usage: -slowspam [delay_seconds] [count] [text]")
        await update.message.reply_text("Example: -slowspam 5 10 Hello World")
        return
    
    try:
        delay = float(parts[1])
        count = int(parts[2])
        text = parts[3]
    except:
        await update.message.reply_text("❌ Invalid format! Use: -slowspam [delay] [count] [text]")
        return
    
    chat_id = update.message.chat_id
    reply_id = update.message.reply_to_message.message_id if update.message.reply_to_message else None
    
    for i in range(count):
        tasks = [app.bot.send_message(chat_id=chat_id, text=text, reply_to_message_id=reply_id) for app in apps]
        await asyncio.gather(*tasks, return_exceptions=True)
        if i < count - 1:
            await asyncio.sleep(delay)

# ==================== REPLY RAID COMMANDS ====================

replyraid_targets = {}

async def replyraid_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not check_prefix(update, "replyraid"): return
    if not has_access(update): return
    
    chat_id = update.message.chat_id
    target = update.message.reply_to_message.from_user if update.message.reply_to_message else None
    
    if not target:
        await update.message.reply_text("❌ Reply to a user to start reply raid!")
        return
    
    if chat_id not in replyraid_targets:
        replyraid_targets[chat_id] = set()
    replyraid_targets[chat_id].add(target.id)
    
    await update.message.reply_text(f"🎯 Reply raid enabled for {target.first_name}!")

async def stopreplyraid_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not check_prefix(update, "stopreplyraid"): return
    if not has_access(update): return
    
    chat_id = update.message.chat_id
    if chat_id in replyraid_targets:
        replyraid_targets[chat_id].clear()
        await update.message.reply_text("🛑 Reply raid stopped!")
    else:
        await update.message.reply_text("ℹ️ No active reply raid in this chat!")

# ==================== TAG SPAM COMMAND ====================

async def tagspam_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not check_prefix(update, "tagspam"): return
    if not has_access(update): return
    
    parts = update.message.text.split(" ", 2)
    if len(parts) < 3:
        await update.message.reply_text("Usage: -tagspam [count] @username OR -tagspam [count] [user_id]")
        await update.message.reply_text("Example: -tagspam 20 @fsociety_venom07")
        return
    
    try:
        count = int(parts[1])
        target_input = parts[2]
    except:
        await update.message.reply_text("❌ Invalid format!")
        return
    
    chat_id = update.message.chat_id
    reply_id = update.message.reply_to_message.message_id if update.message.reply_to_message else None
    
    # Extract username or ID
    tag = target_input
    if target_input.startswith('@'):
        tag = target_input
    else:
        try:
            user_id = int(target_input)
            tag = f"[User](tg://user?id={user_id})"
        except:
            await update.message.reply_text("❌ Invalid username or ID!")
            return
    
    # Get lines from custom_lines or use default if empty
    lines = custom_lines.copy() if custom_lines else [
        f"👹 **{tag}** TERI MAUJ HAI! 🔥",
        f"🤡 **{tag}** TU KAHAN HAI?",
        f"⚡ **{tag}** BHAG YAHAN SE!",
        f"💀 **{tag}** TERA KYA HOGA?",
        f"🔪 **{tag}** TARGET LOCKED!"
    ]
    
    for i in range(count):
        line = random.choice(lines)
        text = line.replace("{name}", tag) if "{name}" in line else f"{line} {tag}" if tag else line
        tasks = [app.bot.send_message(chat_id=chat_id, text=text, reply_to_message_id=reply_id) for app in apps]
        await asyncio.gather(*tasks, return_exceptions=True)
        await asyncio.sleep(0.05)

# ==================== BROADCAST COMMAND ====================

async def broadcast_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not check_prefix(update, "broadcast"): return
    if update.message.from_user.id != OWNER_ID:
        await update.message.reply_text("❌ Only Godfather can use this!")
        return
    
    parts = update.message.text.split(" ", 1)
    if len(parts) < 2:
        await update.message.reply_text("❌ Usage: -broadcast [message to send to all bots]")
        return
    
    msg_text = parts[1]
    for app in apps:
        try:
            await app.bot.send_message(chat_id=update.message.chat_id, text=f"📢 BROADCAST:\n{msg_text}")
        except:
            pass
    
    await update.message.reply_text("✅ Broadcast sent from all bots!")

# ==================== CLONE COMMAND ====================

async def clone_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not check_prefix(update, "clone"): return
    if not has_access(update): return
    
    if not update.message.reply_to_message:
        await update.message.reply_text("❌ Reply to a message to clone it!")
        return
    
    parts = update.message.text.split(" ", 1)
    count = int(parts[1]) if len(parts) > 1 and parts[1].isdigit() else 5
    
    chat_id = update.message.chat_id
    reply_msg = update.message.reply_to_message
    
    for _ in range(count):
        if reply_msg.text:
            tasks = [app.bot.send_message(chat_id=chat_id, text=reply_msg.text) for app in apps]
        elif reply_msg.photo:
            tasks = [app.bot.send_photo(chat_id=chat_id, photo=reply_msg.photo[-1].file_id) for app in apps]
        elif reply_msg.sticker:
            tasks = [app.bot.send_sticker(chat_id=chat_id, sticker=reply_msg.sticker.file_id) for app in apps]
        elif reply_msg.voice:
            tasks = [app.bot.send_voice(chat_id=chat_id, voice=reply_msg.voice.file_id) for app in apps]
        else:
            await update.message.reply_text("❌ Unsupported media type!")
            return
        
        await asyncio.gather(*tasks, return_exceptions=True)
        await asyncio.sleep(0.05)

# ==================== REVERT COMMAND ====================

async def revert_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not check_prefix(update, "revert"): return
    if not has_access(update): return
    
    chat_id = update.message.chat_id
    
    # Stop all active raids in this chat
    hehe_running[chat_id] = False
    gc_running[chat_id] = False
    abbol_running[chat_id] = False
    venom_running[chat_id] = False
    sraid_running[chat_id] = False
    picraid_running[chat_id] = False
    
    if chat_id in rr_target_users:
        rr_target_users[chat_id].clear()
    if chat_id in replyraid_targets:
        replyraid_targets[chat_id].clear()
    
    await update.message.reply_text("🔄 **All raids reverted/stopped in this chat!**")

# ==================== STATS COMMAND ====================

async def stats_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not check_prefix(update, "stats"): return
    if not has_access(update): return
    
    stats_text = (
        f"📊 **BOT STATISTICS**\n\n"
        f"🤖 Active Bots: {len(apps)}\n"
        f"👑 Sudo Users: {len(sudo_users)}\n"
        f"🎵 Saved Voices: {len(voice_list)}\n"
        f"📝 Custom Lines: {len(custom_lines)}\n"
        f"🎯 Sticker Bank: {len(sticker_list)}\n"
        f"🖼️ Photo Bank: {len(photo_list)}\n\n"
        f"🔥 All systems operational!"
    )
    await update.message.reply_text(stats_text, parse_mode="Markdown")

# ==================== AUTO REPLY RAID HANDLER ====================

async def auto_reply_raid_handler_enhanced(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not update.message or not update.message.from_user:
        return
    
    chat_id = update.message.chat_id
    user_id = update.message.from_user.id
    
    # Check both rr_target_users and replyraid_targets
    if chat_id in rr_target_users and user_id in rr_target_users[chat_id]:
        random_line = random.choice(abbol_lines).format(name=update.message.from_user.first_name)
        tasks = [app.bot.send_message(chat_id=chat_id, text=random_line, reply_to_message_id=update.message.message_id) for app in apps]
        await asyncio.gather(*tasks, return_exceptions=True)
    
    if chat_id in replyraid_targets and user_id in replyraid_targets[chat_id]:
        # Use custom_lines if available, else use abbol_lines
        lines = custom_lines if custom_lines else abbol_lines
        random_line = random.choice(lines)
        if "{name}" in random_line:
            random_line = random_line.format(name=update.message.from_user.first_name)
        tasks = [app.bot.send_message(chat_id=chat_id, text=random_line, reply_to_message_id=update.message.message_id) for app in apps]
        await asyncio.gather(*tasks, return_exceptions=True)

async def demote_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not check_prefix(update, "demote"): return
    chat_id = update.message.chat_id
    if not await is_user_admin(chat_id, update.message.from_user.id, context) and update.message.from_user.id != OWNER_ID:
        return
        
    if not update.message.reply_to_message: return
    target_user = update.message.reply_to_message.from_user
    try:
        await context.bot.promote_chat_member(
            chat_id=chat_id, user_id=target_user.id,
            can_change_info=False, can_post_messages=False, can_edit_messages=False,
            can_delete_messages=False, can_invite_users=False, can_restrict_members=False,
            can_pin_messages=False, can_promote_members=False
        )
        await update.message.reply_text(f"📉 {target_user.first_name} se admin pad chin liya gaya!")
    except Exception as e:
        await update.message.reply_text(f"Error: {e}")

# --- ORIGINAL FUNCTIONALITIES (WITH FIXES) ---

async def help_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not check_prefix(update, "help"): return
    if not has_access(update): return
    
    help_text = (
        f"{HEADER}"
        f"⚡ CONTROL CENTER\n\n"
        f"◆ ATTACK & RAID\n"
        f"  `-spam [count] [text]` » `Multi-bot text flood`\n"
        f"  `-hehe [text]` » `Infinite reply loop`\n"
        f"  `-gc [title]` » `Dynamic group name loop`\n"
        f"  `-abbol [name]` » `Target manual attack`\n"
        f"  `-venom` » `Venom line raid loop`\n"
        f"  `-rrgod` » `Auto responder lock`\n\n"
        f"◆ STICKER & MEDIA BANK\n"
        f"  `-sadd` | `-sdel` | `-slist` » `Sticker storage`\n"
        f"  `-sraid` » `Sticker flood raid`\n"
        f"  `-savepic` | `-delpic` | `-listpic` » `Photo storage`\n"
        f"  `-picraid` | `-spicraid` » `Image flood raid`\n\n"
        f"◆ GROUP MODERATION\n"
        f"  `-mute` | `-unmute` » `Silence target`\n"
        f"  `-gmute` | `-sgmute` » `Group silence switch`\n"
        f"  `-ban` | `-unban` » `Target eviction`\n"
        f"  `-lock [all|msg|media|sticker|gif]` » `Restrict`\n"
        f"  `-promote` | `-demote` » `Admin access`\n"
        f"  `-purge [n]` | `-purgebot` | `-delall` » `Erase history`\n\n"
        f"◆ SYSTEM & TELEMETRY\n"
        f"  `-info` » `Target intel report`\n"
        f"  `-id` » `Fetch telegram IDs`\n"
        f"  `-ping` » `Server response time`\n"
        f"  `-lebeta` | `-hatt` | `-listuser` » `Sudo database`\n\n"
        f"━━━━━━━━━━━━━━\n"
        f"✦ Emergency Interrupt » `-stopp`"

        f"◈ *VOICE MODULE*\n"
        f"✦ `-vsave` : Save replied voice / audio / video note\n"
        f"✦ `-vlist` : View total saved voices count\n"
        f"✦ `-vdel` : Delete replied voice from database\n"
        f"✦ `-vraid [count] [name]` : Deploy saved voice loop\n\n"
        
        f"◈ *CUSTOM TEXT MODULE*\n"
        f"✦ `-cadd [line]` : Save custom text line\n"
        f"✦ `-clist` : View all stored custom lines\n"
        f"✦ `-cdel [num/text]` : Delete custom line by index or text\n"
        f"✦ `-craid [count] [target]` : Trigger stored line sequence\n\n"
        
        f"◈ *TARGETING & SPAM MODULE*\n"
        f"✦ `-slowspam [delay] [count] [text]` : Interval-based messaging\n"
        f"✦ `-replyraid` : Enable auto-reply target mode (reply to user)\n"
        f"✦ `-stopreplyraid` : Disable auto-reply target mode\n"
        f"✦ `-tagspam [count] [@user/id]` : Execute target mention sequence\n\n"
        
        f"◈ *SYSTEM & UTILITY MODULE*\n"
        f"✦ `-broadcast [msg]` : Transmit message across active bots\n"
        f"✦ `-clone [count]` : Echo/clone target message or media\n"
        f"✦ `-revert` : Emergency stop / clear all active operations in chat\n"
        f"✦ `-stats` : Fetch telemetry, active bots & database counters\n\n"
        
        f"━━━━━━━━━━━━━━━━━━━━\n"
        f"*SYSTEM STATUS:* `ONLINE` | *ACCESS LEVEL:* `AUTHORIZED`"
    )
    
    # Help video ke saath send karega
    try:
        await update.message.reply_video(video=HELP_VIDEO)
    except Exception:
        pass
    await update.message.reply_text(help_text, parse_mode="Markdown")

async def spam_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not check_prefix(update, "spam"): return
    if not has_access(update): return
    try:
        parts = update.message.text.split(" ", 2)
        count = int(parts[1])
        text = parts[2]
        chat_id = update.message.chat_id
        for _ in range(count):
            tasks = [app.bot.send_message(chat_id=chat_id, text=text) for app in apps]
            await asyncio.gather(*tasks, return_exceptions=True)
            await asyncio.sleep(0.05)
    except Exception: pass

async def hehe_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not check_prefix(update, "hehe"): return
    if not has_access(update): return
    chat_id = update.message.chat_id
    if not update.message.reply_to_message: return
    parts = update.message.text.split(" ", 1)
    if len(parts) < 2: return
    text = parts[1]
    reply_msg_id = update.message.reply_to_message.message_id
    hehe_running[chat_id] = True
    while hehe_running.get(chat_id, False):
        tasks = [app.bot.send_message(chat_id=chat_id, text=text, reply_to_message_id=reply_msg_id) for app in apps]
        await asyncio.gather(*tasks, return_exceptions=True)
        await asyncio.sleep(0.05)

async def solo_bot_gc_worker(bot_app, chat_id, target_name):
    idx = random.randint(0, len(gc_names) - 1)
    while gc_running.get(chat_id, False):
        template = gc_names[idx % len(gc_names)]
        new_title = template.format(name=target_name)
        try:
            await bot_app.bot.set_chat_title(chat_id=chat_id, title=new_title)
            idx += 1
            for _ in range(30):
                if not gc_running.get(chat_id, False): break
                await asyncio.sleep(0.1)
        except Exception:
            idx += 1
            await asyncio.sleep(1)

async def gc_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not check_prefix(update, "gc"): return
    if not has_access(update): return
    chat_id = update.message.chat_id
    parts = update.message.text.split(" ", 1)
    if len(parts) < 2: return
    target_name = parts[1]
    gc_running[chat_id] = True
    for app in apps:
        asyncio.create_task(solo_bot_gc_worker(app, chat_id, target_name))

async def abbol_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not check_prefix(update, "abbol"): return
    if not has_access(update): return
    chat_id = update.message.chat_id
    parts = update.message.text.split(" ", 1)
    if len(parts) < 2: return
    target_name = parts[1]
    abbol_running[chat_id] = True
    while abbol_running.get(chat_id, False):
        for line in abbol_lines:
            if not abbol_running.get(chat_id, False): break
            text_to_send = line.format(name=target_name)
            tasks = [app.bot.send_message(chat_id=chat_id, text=text_to_send) for app in apps]
            await asyncio.gather(*tasks, return_exceptions=True)
            await asyncio.sleep(0.05)

async def venom_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not check_prefix(update, "venom"): return
    if not has_access(update): return
    chat_id = update.message.chat_id
    if not update.message.reply_to_message: return
    target_user = update.message.reply_to_message.from_user
    reply_msg_id = update.message.reply_to_message.message_id
    venom_running[chat_id] = True
    while venom_running.get(chat_id, False):
        for line in abbol_lines:
            if not venom_running.get(chat_id, False): break
            text_to_send = line.format(name=target_user.first_name)
            tasks = [app.bot.send_message(chat_id=chat_id, text=text_to_send, reply_to_message_id=reply_msg_id) for app in apps]
            await asyncio.gather(*tasks, return_exceptions=True)
            await asyncio.sleep(0.05)

async def rrgod_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not check_prefix(update, "rrgod"): return
    if not has_access(update): return
    chat_id = update.message.chat_id
    if not update.message.reply_to_message: return
    target_user = update.message.reply_to_message.from_user
    if chat_id not in rr_target_users:
        rr_target_users[chat_id] = set()
    rr_target_users[chat_id].add(target_user.id)
    await update.message.reply_text("🎯 TARGET LOCKED!")

async def auto_reply_raid_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not update.message or not update.message.from_user: return
    chat_id = update.message.chat_id
    user_id = update.message.from_user.id
    if chat_id in rr_target_users and user_id in rr_target_users[chat_id]:
        random_line = random.choice(abbol_lines).format(name=update.message.from_user.first_name)
        tasks = [app.bot.send_message(chat_id=chat_id, text=random_line, reply_to_message_id=update.message.message_id) for app in apps]
        await asyncio.gather(*tasks, return_exceptions=True)

async def lebeta_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not check_prefix(update, "lebeta"): return
    if update.message.from_user.id != OWNER_ID: return
    if not update.message.reply_to_message: return
    target_user = update.message.reply_to_message.from_user
    sudo_users.add(target_user.id)
    save_sudo_users()
    await update.message.reply_text(f"✅ **Le beta, aish kar!** {target_user.first_name} whitelisted permanently.")

async def hatt_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not check_prefix(update, "hatt"): return
    if update.message.from_user.id != OWNER_ID: return
    if not update.message.reply_to_message: return
    target_user = update.message.reply_to_message.from_user
    if target_user.id in sudo_users:
        sudo_users.remove(target_user.id)
        save_sudo_users()
        await update.message.reply_text(f"⚡ **Hatt saale!** Access revoked.")

async def listuser_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not check_prefix(update, "listuser"): return
    if not has_access(update): return
    if not sudo_users:
        await update.message.reply_text("👑 Empty database.")
        return
    msg = "👤 **PERMANENT BOT ACCESS USERS:**\n\n"
    for i, u_id in enumerate(sudo_users, 1):
        msg += f"🔹 {i}. User ID: `{u_id}`\n"
    await update.message.reply_text(msg, parse_mode="Markdown")

async def cleanuser_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not check_prefix(update, "cleanuser"): return
    if update.message.from_user.id != OWNER_ID: return
    sudo_users.clear()
    save_sudo_users()
    await update.message.reply_text("💥 **DATABASE CLEARED!**")

# --- FIXED INSTANT INTERCEPT STOP SWITCH ---
async def stop_processor(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not has_access(update): return
    chat_id = update.message.chat_id
    text = update.message.text.strip().lower() if update.message and update.message.text else ""
    
    if text.startswith("-stophe"):
        hehe_running[chat_id] = False
        await update.message.reply_text("☠️ Hehe loops terminated.")
    elif text.startswith("-stopgc"):
        gc_running[chat_id] = False
        await update.message.reply_text("☠️ GC Loop terminated.")
    elif text.startswith("-stopbol"):
        abbol_running[chat_id] = False
        await update.message.reply_text("☠️ Abbol terminated.")
    elif text.startswith("-svenom"):
        venom_running[chat_id] = False
        await update.message.reply_text("☠️ Venom flow broke.")
    elif text.startswith("-rrstop"):
        if chat_id in rr_target_users:
            rr_target_users[chat_id].clear()
        await update.message.reply_text("☠️ Target auto-response dropped.")
    elif text.startswith("-stopp"):
        hehe_running[chat_id] = False
        gc_running[chat_id] = False
        abbol_running[chat_id] = False
        venom_running[chat_id] = False
        if chat_id in rr_target_users:
            rr_target_users[chat_id].clear()
        await update.message.reply_text("🛑 **ALL SYSTEMS INSTANTLY SHUT DOWN!**")

HEADER = "◈ ENΞMIES FSOCIETY ◈\n\n"

def build_mention(user):
    return f"[{user.first_name}](tg://user?id={user.id})"

# --- SYSTEM & INTEL COMMANDS ---

async def ping_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not check_prefix(update, "ping"): return
    if not has_access(update): return
    
    start_time = time.time()
    msg = await update.message.reply_text(f"{HEADER}⚡ `Connecting...`", parse_mode="Markdown")
    end_time = time.time()
    latency = round((end_time - start_time) * 1000, 2)
    
    response = (
        f"{HEADER}"
        f"⚡ SYSTEM PERFORMANCE\n\n"
        f"◆ Latency   » `{latency}ms`\n"
        f"◆ Active Bots » `{len(BOT_TOKENS)}` Engine(s)\n"
        f"◆ Status     » `Online`\n\n"
        f"━━━━━━━━━━━━━━\n"
        f"✦ System Operating Normally"
    )
    await msg.edit_text(response, parse_mode="Markdown")

async def id_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not check_prefix(update, "id"): return
    if not has_access(update): return
    
    chat_id = update.message.chat_id
    user = update.message.from_user
    reply = update.message.reply_to_message
    
    target_text = f"◆ Target User ID » `{reply.from_user.id}`\n" if reply else ""
    
    msg = (
        f"{HEADER}"
        f"⚡ IDENTIFICATION\n\n"
        f"◆ Chat ID      » `{chat_id}`\n"
        f"◆ Your User ID » `{user.id}`\n"
        f"{target_text}\n"
        f"━━━━━━━━━━━━━━\n"
        f"✦ Telemetry Fetched"
    )
    await update.message.reply_text(msg, parse_mode="Markdown")

async def info_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not check_prefix(update, "info"): return
    if not has_access(update): return
    
    target = update.message.reply_to_message.from_user if update.message.reply_to_message else update.message.from_user
    is_admin = await is_user_admin(update.message.chat_id, target.id, context)
    
    msg = (
        f"{HEADER}"
        f"⚡ TARGET TELEMETRY\n\n"
        f"◆ Name       » {build_mention(target)}\n"
        f"◆ User ID    » `{target.id}`\n"
        f"◆ Username   » `@{target.username or 'N/A'}`\n"
        f"◆ Admin      » `{is_admin}`\n"
        f"◆ Access Level » `{'Godfather' if target.id == OWNER_ID else ('Sudo' if target.id in sudo_users else 'User')}`\n\n"
        f"━━━━━━━━━━━━━━\n"
        f"✦ Intelligence Gathered"
    )
    await update.message.reply_text(msg, parse_mode="Markdown")


# --- STICKER RAID COMMANDS ---

async def sadd_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not check_prefix(update, "sadd"): return
    if not has_access(update): return
    reply = update.message.reply_to_message
    if not reply or not reply.sticker:
        await update.message.reply_text(f"{HEADER}⚡ `Reply to a sticker to save.`", parse_mode="Markdown")
        return
    file_id = reply.sticker.file_id
    if file_id not in sticker_list:
        sticker_list.append(file_id)
        save_stickers()
        await update.message.reply_text(f"{HEADER}⚡ DATABASE UPDATED\n\n◆ Sticker Saved » `{len(sticker_list)} Total`\n\n✦ Access Granted", parse_mode="Markdown")

async def sdel_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not check_prefix(update, "sdel"): return
    if not has_access(update): return
    reply = update.message.reply_to_message
    if reply and reply.sticker and reply.sticker.file_id in sticker_list:
        sticker_list.remove(reply.sticker.file_id)
        save_stickers()
        await update.message.reply_text(f"{HEADER}⚡ `Sticker removed from database.`", parse_mode="Markdown")

async def slist_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not check_prefix(update, "slist"): return
    if not has_access(update): return
    await update.message.reply_text(f"{HEADER}⚡ STICKER STORAGE\n\n◆ Total Items » `{len(sticker_list)}`\n\n✦ Storage Operational", parse_mode="Markdown")

async def sraid_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not check_prefix(update, "sraid"): return
    if not has_access(update): return
    if not sticker_list:
        await update.message.reply_text(f"{HEADER}⚡ `Sticker database empty. Add stickers using -sadd.`", parse_mode="Markdown")
        return
        
    chat_id = update.message.chat_id
    reply = update.message.reply_to_message
    reply_id = reply.message_id if reply else None
    
    sraid_running[chat_id] = True
    while sraid_running.get(chat_id, False):
        stk = random.choice(sticker_list)
        tasks = [app.bot.send_sticker(chat_id=chat_id, sticker=stk, reply_to_message_id=reply_id) for app in apps]
        await asyncio.gather(*tasks, return_exceptions=True)
        await asyncio.sleep(0.08)


# --- PHOTO RAID COMMANDS ---

async def savepic_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not check_prefix(update, "savepic"): return
    if not has_access(update): return
    reply = update.message.reply_to_message
    if not reply or not reply.photo:
        await update.message.reply_text(f"{HEADER}⚡ `Reply to an image to save.`", parse_mode="Markdown")
        return
    file_id = reply.photo[-1].file_id
    if file_id not in photo_list:
        photo_list.append(file_id)
        save_photos()
        await update.message.reply_text(f"{HEADER}⚡ DATABASE UPDATED\n\n◆ Photo Saved » `{len(photo_list)} Total`\n\n✦ Access Granted", parse_mode="Markdown")

async def delpic_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not check_prefix(update, "delpic"): return
    if not has_access(update): return
    reply = update.message.reply_to_message
    if reply and reply.photo and reply.photo[-1].file_id in photo_list:
        photo_list.remove(reply.photo[-1].file_id)
        save_photos()
        await update.message.reply_text(f"{HEADER}⚡ `Photo removed from database.`", parse_mode="Markdown")

async def listpic_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not check_prefix(update, "listpic"): return
    if not has_access(update): return
    await update.message.reply_text(f"{HEADER}⚡ MEDIA STORAGE\n\n◆ Total Photos » `{len(photo_list)}`\n\n✦ Operational", parse_mode="Markdown")

async def picraid_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not (check_prefix(update, "picraid") or check_prefix(update, "spicraid")): return
    if not has_access(update): return
    if not photo_list:
        await update.message.reply_text(f"{HEADER}⚡ `Photo database empty. Save photos using -savepic.`", parse_mode="Markdown")
        return
        
    chat_id = update.message.chat_id
    reply = update.message.reply_to_message
    reply_id = reply.message_id if reply else None
    
    picraid_running[chat_id] = True
    while picraid_running.get(chat_id, False):
        pic = random.choice(photo_list)
        tasks = [app.bot.send_photo(chat_id=chat_id, photo=pic, reply_to_message_id=reply_id) for app in apps]
        await asyncio.gather(*tasks, return_exceptions=True)
        await asyncio.sleep(0.1)


# --- LOCKS & CLEANUP COMMANDS ---

async def lock_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not check_prefix(update, "lock"): return
    if not has_access(update): return
    chat_id = update.message.chat_id
    
    args = context.args
    if not args:
        await update.message.reply_text(f"{HEADER}⚡ LOCK CONTROL\n\n◆ Usage » `-lock [all|msg|media|sticker|gif]`", parse_mode="Markdown")
        return
        
    mode = args[0].lower()
    perms = ChatPermissions()
    
    if mode in ["all", "msg"]: perms = ChatPermissions(can_send_messages=False)
    elif mode == "media": perms = ChatPermissions(can_send_messages=True, can_send_photos=False, can_send_videos=False)
    elif mode in ["sticker", "gif"]: perms = ChatPermissions(can_send_messages=True, can_send_other_messages=False)
    
    try:
        await context.bot.set_chat_permissions(chat_id=chat_id, permissions=perms)
        await update.message.reply_text(f"{HEADER}⚡ PERMISSIONS UPDATE\n\n◆ Locked Mode » `{mode.upper()}`", parse_mode="Markdown")
    except Exception as e:
        await update.message.reply_text(f"{HEADER}⚡ `Execution Error: {e}`", parse_mode="Markdown")

async def delall_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not check_prefix(update, "delall"): return
    if not has_access(update): return
    chat_id = update.message.chat_id
    reply = update.message.reply_to_message
    
    if not reply:
        await update.message.reply_text(f"{HEADER}⚡ `Reply to a user message to clear history.`", parse_mode="Markdown")
        return
        
    current_id = update.message.message_id
    deleted = 0
    
    for msg_id in range(current_id, current_id - 100, -1):
        try:
            await context.bot.delete_message(chat_id=chat_id, message_id=msg_id)
            deleted += 1
        except Exception: pass
        
    await update.message.reply_text(f"{HEADER}⚡ PURGE COMPLETE\n\n◆ Traced & Cleaned Messages » `{deleted}`", parse_mode="Markdown")

async def start_multi_bots():
    for token in BOT_TOKENS:
        app = Application.builder().token(token).build()
        
        # Priority Group 0 handlers to break running infinite async tasks safely
        app.add_handler(MessageHandler(filters.TEXT & filters.Regex(r'(?i)^-stop'), stop_processor), group=0)
        app.add_handler(MessageHandler(filters.TEXT & filters.Regex(r'(?i)^-svenom'), stop_processor), group=0)
        app.add_handler(MessageHandler(filters.TEXT & filters.Regex(r'(?i)^-rrstop'), stop_processor), group=0)
        
        # Management Handlers
        app.add_handler(MessageHandler(filters.TEXT & filters.Regex(r'(?i)^-mute$'), mute_cmd))
        app.add_handler(MessageHandler(filters.TEXT & filters.Regex(r'(?i)^-unmute$'), unmute_cmd))
        app.add_handler(MessageHandler(filters.TEXT & filters.Regex(r'(?i)^-gmute$'), gmute_cmd))
        app.add_handler(MessageHandler(filters.TEXT & filters.Regex(r'(?i)^-sgmute$'), sgmute_cmd))
        app.add_handler(MessageHandler(filters.TEXT & filters.Regex(r'(?i)^-ban$'), ban_cmd))
        app.add_handler(MessageHandler(filters.TEXT & filters.Regex(r'(?i)^-unban$'), unban_cmd))
        app.add_handler(MessageHandler(filters.TEXT & filters.Regex(r'(?i)^-purge'), purge_cmd))
        app.add_handler(MessageHandler(filters.TEXT & filters.Regex(r'(?i)^-purgebot$'), purgebot_cmd))
        app.add_handler(MessageHandler(filters.TEXT & filters.Regex(r'(?i)^-promote$'), promote_cmd))
        app.add_handler(MessageHandler(filters.TEXT & filters.Regex(r'(?i)^-demote$'), demote_cmd))

        # Voice Commands
        app.add_handler(MessageHandler(filters.TEXT & filters.Regex(r'(?i)^-vsave$'), vsave_cmd))
        app.add_handler(MessageHandler(filters.TEXT & filters.Regex(r'(?i)^-vlist$'), vlist_cmd))
        app.add_handler(MessageHandler(filters.TEXT & filters.Regex(r'(?i)^-vdel$'), vdel_cmd))
        app.add_handler(MessageHandler(filters.TEXT & filters.Regex(r'(?i)^-vraid'), vraid_cmd))

        # Custom Lines Commands
        app.add_handler(MessageHandler(filters.TEXT & filters.Regex(r'(?i)^-cadd'), cadd_cmd))
        app.add_handler(MessageHandler(filters.TEXT & filters.Regex(r'(?i)^-clist$'), clist_cmd))
        app.add_handler(MessageHandler(filters.TEXT & filters.Regex(r'(?i)^-cdel'), cdel_cmd))
        app.add_handler(MessageHandler(filters.TEXT & filters.Regex(r'(?i)^-craid'), craid_cmd))

        # Slow Spam
        app.add_handler(MessageHandler(filters.TEXT & filters.Regex(r'(?i)^-slowspam'), slowspam_cmd))

        # Reply Raid
        app.add_handler(MessageHandler(filters.TEXT & filters.Regex(r'(?i)^-replyraid$'), replyraid_cmd))
        app.add_handler(MessageHandler(filters.TEXT & filters.Regex(r'(?i)^-stopreplyraid$'), stopreplyraid_cmd))

        # Tag Spam
        app.add_handler(MessageHandler(filters.TEXT & filters.Regex(r'(?i)^-tagspam'), tagspam_cmd))

        # Broadcast, Clone, Revert, Stats
        app.add_handler(MessageHandler(filters.TEXT & filters.Regex(r'(?i)^-broadcast'), broadcast_cmd))
        app.add_handler(MessageHandler(filters.TEXT & filters.Regex(r'(?i)^-clone'), clone_cmd))
        app.add_handler(MessageHandler(filters.TEXT & filters.Regex(r'(?i)^-revert$'), revert_cmd))
        app.add_handler(MessageHandler(filters.TEXT & filters.Regex(r'(?i)^-stats$'), stats_cmd))

        # Enhanced auto reply handler (replace existing one)
        app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, auto_reply_raid_handler_enhanced), group=1)

        # System & Intel
        app.add_handler(MessageHandler(filters.TEXT & filters.Regex(r'(?i)^-ping$'), ping_cmd))
        app.add_handler(MessageHandler(filters.TEXT & filters.Regex(r'(?i)^-id$'), id_cmd))
        app.add_handler(MessageHandler(filters.TEXT & filters.Regex(r'(?i)^-info$'), info_cmd))
        
        # Sticker Bank & Raid
        app.add_handler(MessageHandler(filters.TEXT & filters.Regex(r'(?i)^-sadd$'), sadd_cmd))
        app.add_handler(MessageHandler(filters.TEXT & filters.Regex(r'(?i)^-sdel$'), sdel_cmd))
        app.add_handler(MessageHandler(filters.TEXT & filters.Regex(r'(?i)^-slist$'), slist_cmd))
        app.add_handler(MessageHandler(filters.TEXT & filters.Regex(r'(?i)^-sraid$'), sraid_cmd))
        
        # Photo Bank & Raid
        app.add_handler(MessageHandler(filters.TEXT & filters.Regex(r'(?i)^-savepic$'), savepic_cmd))
        app.add_handler(MessageHandler(filters.TEXT & filters.Regex(r'(?i)^-delpic$'), delpic_cmd))
        app.add_handler(MessageHandler(filters.TEXT & filters.Regex(r'(?i)^-listpic$'), listpic_cmd))
        app.add_handler(MessageHandler(filters.TEXT & filters.Regex(r'(?i)^-(picraid|spicraid)$'), picraid_cmd))
        
        # Moderation & Locks
        app.add_handler(MessageHandler(filters.TEXT & filters.Regex(r'(?i)^-lock'), lock_cmd))
        app.add_handler(MessageHandler(filters.TEXT & filters.Regex(r'(?i)^-delall$'), delall_cmd))
        
        # Main Commands
        app.add_handler(MessageHandler(filters.TEXT & filters.Regex(r'(?i)^-help$'), help_cmd))
        app.add_handler(MessageHandler(filters.TEXT & filters.Regex(r'(?i)^-spam'), spam_cmd))
        app.add_handler(MessageHandler(filters.TEXT & filters.Regex(r'(?i)^-hehe'), hehe_cmd))
        app.add_handler(MessageHandler(filters.TEXT & filters.Regex(r'(?i)^-gc'), gc_cmd))
        app.add_handler(MessageHandler(filters.TEXT & filters.Regex(r'(?i)^-abbol'), abbol_cmd))
        app.add_handler(MessageHandler(filters.TEXT & filters.Regex(r'(?i)^-venom'), venom_cmd))
        app.add_handler(MessageHandler(filters.TEXT & filters.Regex(r'(?i)^-rrgod'), rrgod_cmd))
        app.add_handler(MessageHandler(filters.TEXT & filters.Regex(r'(?i)^-lebeta'), lebeta_cmd))
        app.add_handler(MessageHandler(filters.TEXT & filters.Regex(r'(?i)^-hatt'), hatt_cmd))
        app.add_handler(MessageHandler(filters.TEXT & filters.Regex(r'(?i)^-listuser$'), listuser_cmd))
        app.add_handler(MessageHandler(filters.TEXT & filters.Regex(r'(?i)^-cleanuser$'), cleanuser_cmd))
        app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, auto_reply_raid_handler), group=1)
        
        await app.initialize()
        await app.start()
        await app.updater.start_polling()
        apps.append(app)
    
    print("🔥 Saare bots chalu ho gaye hain! Mute/Ban integration perfectly configured. 🔥")
    while True:
        await asyncio.sleep(3600)

def main():
    logging.basicConfig(level=logging.WARNING)
    try:
        asyncio.run(start_multi_bots())
    except (KeyboardInterrupt, SystemExit):
        pass

if __name__ == '__main__':
    main()