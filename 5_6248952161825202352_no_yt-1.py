import asyncio
import json
import os
from gtts import gTTS
import random
import time
from datetime import datetime
from telegram import Update, InputSticker, Sticker
from telegram.ext import Application, CommandHandler, ContextTypes, MessageHandler, filters
import logging
from concurrent.futures import ThreadPoolExecutor
from threading import Lock
import itertools
import yt_dlp
import instaloader
from PIL import Image, ImageDraw, ImageFont
import random
from telegram import Update, InputSticker, Sticker, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, ContextTypes, MessageHandler, filters, CallbackQueryHandler

# ---------------------------
# CONFIG
# ---------------------------
TOKENS = [
"8826873679:AAGV_yEsIcY5KKPrFNY0WV1J3LMXIEpVpvU",
"8835607008:AAHU6CXtuJ1seyGpdESPky198hCvINQTNjo",
"8920145553:AAEW7rt9HVHWipYNG2PLcpUjgo_Ow0DXVKU",
"8683377821:AAHbB-feRSVK3UE8TzLXEBdOM9rIcmIHCZ0",
"8623850821:AAEW8FNmAKazPSsTUkeoYw-pLeOidNI8edI",
"8803426024:AAGfJwD_eF-zhKT2UizQmBM9-YU4hz0zt9M",
"8932472238:AAHxsTZIalQmjS3fOWyjET6XYTd8MUNcyHU",
"8913899542:AAHcDae6BjLN3Lg7hZwYZqO8CObDW5EgAIU",
" 8721716425:AAG5b5CYsyTzm7fkQOEQHS_0zQ92mHmHT1s",
"8853537733:AAGrJ_Ngx0TBjbTJ8WOpCAfzcAx4h89HlJ8",
"8750088209:AAFV4HoQ8NTMqXEsqxi806cnP5s2TDsxXJ0",
"8406899538:AAFpAwev_nrnCaoDuhXJmu81LzZTNa761U0",
"8736170206:AAHieVTRSxjrJ8I24gDsmPwa64sWQIwT0Es",
"8874528544:AAFcVcsSlApmxdr2_lpQMXVNulI1zCoHbtk",
"8963142668:AAHCCPFomgwHmq0mTT1HzJk4l_Etq3EcWMQ",
"8097754247:AAGjgXKNMjTF7vjDB23t2Hrs_j8I_2gGd1A",
"8779235433:AAEeIQ0cWFqV8Nmk_LJ__uOZdsMS_3kUjJM",
" 8700103022:AAE27aFF1xBf3e1lJbXpYydGGGlHgVQ1bRQ",
" 8785964216:AAGpwKiTx8yMpOhakUmuNoNftAf6-YJoh_4",
"7794004399:AAGneUoe0NktRy3svS6vGUZOhvU6AFcTA4Y",
"8654837219:AAFL2YrA0akvP-lTl9aUzPe7NVOVIUUTjrk",
"8801930715:AAG-uFfEjy75oEvtqj0ePka0p-SQVonmoYo",
"8711917701:AAGGgd_V1GaVvDaidh-jmXVpeG_KUAwjosQ",
"8461701677:AAE6HMZxuVsVDyXcIKi7_MWIWVJ2GAhhjB8",
"8887282274:AAH8-igJAOQQlU6an_-aofjt02bf5lM1akA",
"8909860439:AAH9T5Y1CcfBONqvOsFTY2eRv5sU4Hfbj38",
"8765175833:AAGwSqlYneH0Zx89YwmWliSwalcHI7NgcJI",
"8958526402:AAF0RFy-Zu9qrJCcpnpJczSj5H7KAweBPuE",
"8669416761:AAGvKydznUZAa_7rEVaGMmWieKSFgwJTJ2Y",
"8762850896:AAEw8YcB_0Rk8uaac-tILCm-TbzOyRp60U8",
"8872119685:AAG9oYBn8GgEqaxXA211BDU0hPQAFGYxiPk",
"8914468329:AAHLyIXr3ai38DgXCuiiYT6qPv1huPb_FTQ",
"8804311590:AAEHjI5MdFihChwt5oW-LZxX-tRzZYACtIo",
"8912154785:AAFKVu3EM4oNfdpSvJ6eUFXNeR_o9luxZ74",
"8819152248:AAGNP02Jd5dtW-dZZ1P4ivQzxecEeNaC7r4",
"8860359489:AAF0H-GUjMvkjrelNSdAPNJhbr_vppZOjhc",
"8932663349:AAEuSkvx0BBUozDfQ228TIr2pjkCZ3cDxFs",
"8931408461:AAHxSUJ8T5GY6l5lcjFAYr9G_NK-26URWlc",
"8721716425:AAG5b5CYsyTzm7fkQOEQHS_0zQ92mHmHT1s",
"8785964216:AAGpwKiTx8yMpOhakUmuNoNftAf6-YJoh_4",
"8700103022:AAE27aFF1xBf3e1lJbXpYydGGGlHgVQ1bRQ",
]

OWNER_ID = 8684355772
SUDO_FILE = "sudo.json"
SPAM_THRESHOLD = 10
SPAM_WINDOW = 10    
user_data = {}     

# ---------------------------
# TEXTS (UNCHANGED)
# ---------------------------
RAID_TEXTS = [
    " luca TERA BAAP  (𖤐)", " (𓀐𓂸)- ​🇨​​🇭​​🇺​​🇩​​🇱​​🇪 ", " (´ཀ`)- ​🇹​​🇧​​🇰​​🇧",
    " (×̷̷͜×̷)- ​🇹​​🇲​​🇷​??", " (🜏)- ​🇷​​🇦​​🇳​​🇩​​🇮​​🇰​​🇪", " (⛧)- ​🇱​​🇦​​🇳​​🇬​​🇩​​🇪",
    " (𓄃)- ​🇭​​🇮​​🇯​​🇩​​🇪​", " (𖤐)- ​🇹​​🇲​​🇰​​🇨​", " 🚀 ᴋɪ sᴀᴛʀᴀɴɢɪ ᴄʜᴜᴛ🚀",
    " 🌈 ᴋɪ sᴀᴛʀᴀɴɢɪ ᴄʜᴜᴛ🌈", " 💀 ᴋɪ sᴀᴛʀᴀɴɢɪ ᴄʜᴜᴛ💀", " 🦖 ᴋɪ sᴀᴛʀᴀɴɢɪ ᴄʜᴜᴛ🦖",
    " 🌙 ᴋɪ sᴀᴛʀᴀɴɢɪ ᴄʜᴜᴛ🌙", " 🌺 ᴋɪ sᴀᴛʀᴀɴɢɪ ᴄʜᴜᴛ🌺", " 🧊 ᴋɪ sᴀᴛʀᴀɴɢɪ ᴄʜᴜᴛ🧊",
    " Pɪʟʟᴇ Jᴏʀ Lᴀɢᴀ Sᴘᴀᴍ Kʀ😡", " Pɪʟʟᴇ Jᴏʀ Lᴀɢᴀ Sᴘᴀᴍ Kʀ💀", " Pɪʟʟᴇ Jᴏʀ Lᴀɢᴀ Sᴘᴀᴍ Kʀ🦁",
    " Pɪʟʟᴇ Jᴏʀ Lᴀɢᴀ Sᴘᴀᴍ Kʀ🤍", " Pɪʟʟᴇ Jᴏʀ Lᴀɢᴀ Sᴘᴀᴍ Kʀ😹", " Pɪʟʟᴇ Jᴏʀ Lᴀɢᴀ Sᴘᴀᴍ Kʀ🥺",
    " Pɪʟʟᴇ Jᴏʀ Lᴀɢᴀ Sᴘᴀᴍ Kʀ🙄", " Pɪʟʟᴇ Jᴏʀ Lᴀɢᴀ Sᴘᴀᴍ Kʀ😈", " Pɪʟʟᴇ Jᴏʀ Lᴀɢᴀ Sᴘᴀᴍ Kʀ☺️",
    "  ⫸ 𝙇𝙊𝙒 𝙇𝙀𝙑𝙀𝙇 𝙆𝙐𝙏𝙏𝙀𝙔 ︴🌈", "  ⫸ 𝙇𝙊𝙒 𝙇𝙀𝙑𝙀𝙇 𝙆𝙐𝙏𝙏𝙀𝙔 ︴🎮", "  ⫸ 𝙇𝙊𝙒 𝙇𝙀𝙑𝙀𝙇 𝙆𝙐𝙏𝙏𝙀𝙔 ︴🎤",
    "  ⫸ 𝙇𝙊𝙒 𝙇𝙀𝙑𝙀𝙇 𝙆𝙐𝙏𝙏𝙀𝙔 ︴🦋", "  ⫸ 𝙇𝙊𝙒 𝙇𝙀𝙑𝙀𝙇 𝙆𝙐𝙏𝙏𝙀𝙔 ︴🫠", "  ⫸ 𝙇𝙊𝙒 𝙇𝙀𝙑𝙀𝙇 𝙆𝙐𝙏𝙏𝙀𝙔 ︴🍓",
    "  ⫸ 𝙇𝙊𝙒 𝙇𝙀𝙑𝙀𝙇 𝙆𝙐𝙏𝙏𝙀𝙔 ︴🧬", "  ⫸ 𝙇𝙊𝙒 𝙇𝙀𝙑𝙀𝙇 𝙆𝙐𝙏𝙏𝙀𝙔 ︴🧃", "  ⫸ 𝙇𝙊𝙒 𝙇𝙀𝙑𝙀𝙇 𝙆𝙐𝙏𝙏𝙀𝙔 ︴🍟",
    "  ⫸ 𝙇𝙊𝙒 𝙇𝙀𝙑𝙀𝙇 𝙆𝙐𝙏𝙏𝙀𝙔 ︴🛸", "  ⫸ 𝙇𝙊𝙒 𝙇𝙀𝙑𝙀𝙇 𝙆𝙐𝙏𝙏𝙀𝙔 ︴🐬", "  ⫸ 𝙇𝙊𝙒 𝙇𝙀𝙑𝙀𝙇 𝙆𝙐𝙏𝙏𝙀𝙔 ︴🍫",
    "  ʜ∆ᴄʟᴇ〉 ⭞ ᴛᴍᴋᴄ ￫⋰🍫", "  ʜ∆ᴄʟᴇ〉 ⭞ ᴛᴍᴋᴄ ￫⋰💋", "  ʜ∆ᴄʟᴇ〉 ⭞ ᴛᴍᴋᴄ ￫⋰❤️‍🔥",
    "  ʜ∆ᴄʟᴇ〉 ⭞ ᴛᴍᴋᴄ ￫⋰❤️‍🔥", "  ʜ∆ᴄʟᴇ〉 ⭞ ᴛᴍᴋᴄ ￫⋰❣️", "  ʜ∆ᴄʟᴇ〉 ⭞ ᴛᴍᴋᴄ ￫⋰💚",
    "  ʜ∆ᴄʟᴇ〉 ⭞ ᴛᴍᴋᴄ ￫⋰💖", "  ʜ∆ᴄʟᴇ〉 ⭞ ᴛᴍᴋᴄ ￫⋰🤖", "  ʜ∆ᴄʟᴇ〉 ⭞ ᴛᴍᴋᴄ ￫⋰🥵"
]

SLIDE_TEXTS = [
   "𝘾𝙔𝙐 𝙍𝙀 𝙍𝙉𝘿𝙔𝙆𝙀 𝘽𝘼𝘼𝙋 𝙎𝙀 𝘽𝙃𝙄𝘿𝙉𝙀 𝘼𝘼 𝙂𝙔𝘼?", "𝘾𝙃𝙇 𝘾𝙃𝙐𝘿 𝘼𝘽 𝙍𝙉𝘿 𝙆𝙀 𝙋𝙄𝙇𝙀𝙀",
    "𝙏𝙍𝙔 𝙈𝘼 𝙆𝙊 𝙎𝙃𝙄𝙑𝘼𝙈 𝙋𝘼𝙋𝘼 𝙋𝙀𝙇𝙀", "𝘾𝙃𝙐𝘿𝙂𝙀𝙂𝘼 𝙎𝘼𝘼𝙇 𝘽𝙃𝙍 𝙏𝙐𝙏𝙊 𝘽𝙀𝙏𝘼 🍑",
    "𝙔𝙀𝙃 𝙂𝙍𝙀𝙀𝙑 𝙁𝙔𝙏𝙀𝙍 𝙄𝙎𝙆𝙄 𝙈𝙆𝘽", "𝙃𝙑𝘼𝘽𝘼𝘼𝙕 𝘽𝘼𝙉𝙀𝙂𝘼 𝙏𝙈𝙍",
    "𝙅𝙇𝘿𝙄 𝙅𝙇𝘿𝙄 𝘾𝙃𝙐𝘿 𝙎𝙃𝙄𝙑𝘼𝙈 𝙋𝘼𝙋𝘼 𝘽𝙐𝙎𝙎𝙔 𝙃𝘼𝙄", "𝘾𝙑𝙍 𝙆𝙍 𝙈𝘼𝙅𝘽𝙐𝙍𝙄𝙔𝘼 𝙉𝘼 𝙎𝙐𝙉𝘼",
    "𝙏𝙀𝙍𝙄 𝙈𝘼 𝙆𝘼 𝙋𝘼𝙏𝙄 𝙎𝙃𝙄𝙑𝘼𝙈 𝙃𝘼𝙄", "𝘽𝙃𝘼𝘼𝙂 𝙈𝘼𝙏 𝙋𝙄𝙇𝙇𝙀 𝙊𝙔𝙀",
    "𝘼𝘽𝙀 𝙇𝙊𝘿𝙐 𝙏𝙀𝙍𝙄 𝙂𝘼𝙉𝘿 𝙈𝙀 𝘿𝘼𝙉𝘿𝘼", "𝙎𝙃𝙄𝙑𝘼𝙈 𝙊𝙉 𝙏𝙊𝙋 𝘽𝘼𝘽𝙔",
    "𝙏𝙀𝙍𝙄 𝙈𝘼 𝙆𝙄 𝘾𝙃𝙐𝙏 𝙈𝙀 𝘽𝙊𝙏 𝙆𝘼 𝙇𝙐𝙉𝘿", "𝘽𝙃𝘼𝂂 𝘽𝙃𝙊𝙎𝘿𝙄𝙆𝙀 𝘽𝙃𝘼𝂂",
    "𝘼𝙋𝙉𝙄 𝙈𝙐𝙈𝙈𝙔 𝙆𝙊 𝘽𝙃𝙀𝙅 𝙋𝘼𝙉𝙄 𝙉𝙄𝙆𝘼𝙇𝙉𝘼 𝙃", "𝙏𝙀𝙍𝘼 𝙆𝙃𝘼𝙉𝘿𝘼𝙉 𝙆𝙃𝘼𝙏𝘼𝙈",
    "𝙎𝙃𝙄𝙑𝘼𝙈 𝙆𝙄 𝘿𝙀𝙃𝙎𝙃𝘼𝙏", "𝘽𝘼𝘼𝙋 𝙎𝙀 𝘽𝘼𝙆𝘾𝙃𝙊𝘿𝙄 𝙉𝙃𝙄",
    "𝙏𝙀𝙍𝙄 𝙈𝘼 𝙆𝙊 𝘾𝙃𝙊𝘿 𝘿𝙐𝙉𝙂𝘼", "𝙍𝘼𝙉𝘿𝙄 𝙆𝙀 𝘽𝘼𝘾𝘾𝙃𝙀",
    "𝘼𝐐𝘼𝙏 𝙈𝙀 𝙍𝙀𝙃 𝙇𝙊𝘿𝙀", "𝙏𝙀𝙍𝘼 𝘽𝘼𝘼𝙋 𝙃𝙐 𝙈𝘼𝙄",
    "𝘾𝙃𝘼𝙇 𝙉𝙄𝙆𝘼𝙇 𝘽𝙃𝙊𝙎𝘿𝙄𝙆𝙀", "𝙏𝙀𝙍𝙄 𝙈𝘼 𝙆𝘼 𝘽𝙃𝙊𝙎𝘿𝘼",
    "𝙎𝙃𝙄𝙑𝘼𝙈 𝙄𝙎 𝙂𝙊𝘿", 
    "𝙏𝙀𝙍𝙄 𝙂𝘼𝘼𝙉𝘿 𝙁𝘼𝘼𝘿 𝘿𝙐𝙉𝙂𝘼", "𝙈𝘼𝘼 𝘾𝙃𝙐𝘿𝘼 𝘼𝙋𝙉𝙄",
    
]

KENG_SPAM_TEXTS = [
    "{target}   𝙇𝙊𝙒 𝙇𝙀𝙑𝙀𝙇 𝙆𝙐𝙏𝙏𝙀𝙔🎮",
    "{target}   𝙇𝙊𝙒 𝙇𝙀𝙑𝙀𝙇 𝙆𝙐𝙏𝙏𝙀𝙔🔥", 
    "{target}   𝙇𝙊𝙒 𝙇𝙀𝙑𝙀𝙇 𝙆𝙐𝙏𝙏𝙀𝙔⚡",
    "{target}   𝙇𝙊𝙒 𝙇𝙀𝙑𝙀𝙇 𝙆𝙐𝙏𝙏𝙀𝙔💀",
    "{target}   𝙇𝙊𝙒 𝙇𝙀𝙑𝙀𝙇 𝙆𝙐𝙏𝙏𝙀𝙔🚀",
    "{target}   𝙇𝙊𝙒 𝙇𝙀𝙑𝙀𝙇 𝙆𝙐𝙏𝙏𝙀𝙔👑",
    "{target}   𝙇𝙊𝙒 𝙇𝙀𝙑𝙀𝙇 𝙆𝙐𝙏𝙏𝙀𝙔🎯",
    "{target}   𝙇𝙊𝙒 𝙇𝙀𝙑𝙀𝙇 𝙆𝙐𝙏𝙏𝙀𝙔⚔️",
    "{target}   𝙇𝙊𝙒 𝙇𝙀𝙑𝙀𝙇 𝙆𝙐𝙏𝙏𝙀𝙔🧨",
    "{target}   𝙇𝙊𝙒 𝙇𝙀𝙑𝙀𝙇 𝙆𝙐𝙏𝙏𝙀𝙔🌪️",
    "{target}  ʜ∆ᴄʟᴇ〉 ⭞ ᴛᴍᴋᴄ ￫⋰💋",
    "{target}  ʜ∆ᴄʟᴇ〉 ⭞ ᴛᴍᴋᴄ ￫⋰🔥",
    "{target}  ʜ∆ᴄʟᴇ〉 ⭞ ᴛᴍᴋᴄ ￫⋰⚡",
    "{target}  ʜ∆ᴄʟᴇ〉 ⭞ ᴛᴍᴋᴄ ￫⋰💀",
    "{target}  ʜ∆ᴄʟᴇ〉 ⭞ ᴛᴍᴋᴄ ￫⋰🚀",
    "{target}  ʜ∆ᴄʟᴇ〉 ⭞ ᴛᴍᴋᴄ ￫⋰👑",
    "{target}  ʜ∆ᴄʟᴇ〉 ⭞ ᴛᴍᴋᴄ ￫⋰🎯",
    "{target}  ʜ∆ᴄʟᴇ〉 ⭞ ᴛᴍᴋᴄ ￫⋰⚔️",
    "{target}  ʜ∆ᴄʟᴇ〉 ⭞ ᴛᴍᴋᴄ ￫⋰🧨",
    "{target}  ʜ∆ᴄʟᴇ〉 ⭞ ᴛᴍᴋᴄ ￫⋰🌪️",
    "{target}  ʜ∆ᴄʟᴇ〉 ⭞ ᴛᴍᴋᴄ ￫⋰🎮",
    "{target}  ʜ∆ᴄʟᴇ〉 ⭞ ᴛᴍᴋᴄ ￫⋰🖤",
    "{target}  ʜ∆ᴄʟᴇ〉 ⭞ ᴛᴍᴋᴄ ￫⋰💥",
    "{target}  ʜ∆ᴄʟᴇ〉 ⭞ ᴛᴍᴋᴄ ￫⋰🌟",
    "{target}  ʜ∆ᴄʟᴇ〉 ⭞ ᴛᴍᴋᴄ ￫⋰😈",
    "{target}  ᴛᴇʀɪ  ᴍᴀᴀ  ᴄʜᴏᴅ  ᴋᴇ  ᴍᴀᴀʀ  ᴅᴜɴɢᴀ  (🜏)- ​🇷🇦🇳🇩🇮🇰🇪❤️",
    "{target}  ᴛᴇʀɪ  ᴍᴀᴀ  ᴄʜᴏᴅ  ᴋᴇ  ᴍᴀᴀʀ  ᴅᴜɴɢᴀ  (🜏)- ​🇷🇦🇳🇩🇮🇰🇪💛",
    "{target}  ᴛᴇʀɪ  ᴍᴀᴀ  ᴄʜᴏᴅ  ᴋᴇ  ᴍᴀᴀʀ  ᴅᴜɴɢᴀ  (🜏)- ​🇷🇦🇳🇩🇮🇰🇪💜",
    "{target}  ᴛᴇʀɪ  ᴍᴀᴀ  ᴄʜᴏᴅ  ᴋᴇ  ᴍᴀᴀʀ  ᴅᴜɴɢᴀ  (🜏)- ​🇷🇦🇳🇩🇮🇰🇪💙",
    "{target}  ᴛᴇʀɪ  ᴍᴀᴀ  ᴄʜᴏᴅ  ᴋᴇ  ᴍᴀᴀʀ  ᴅᴜɴɢᴀ  (🜏)- ​🇷🇦🇳🇩🇮🇰🇪🤍",
    "{target}  ᴛᴇʀɪ  ᴍᴀᴀ  ᴄʜᴏᴅ  ᴋᴇ  ᴍᴀᴀʀ  ᴅᴜɴɢᴀ  (🜏)- ​🇷🇦🇳🇩🇮🇰🇪🤎",
    "{target}  ᴛᴇʀɪ  ᴍᴀᴀ  ᴄʜᴏᴅ  ᴋᴇ  ᴍᴀᴀʀ  ᴅᴜɴɢᴀ  (🜏)- ​🇷🇦🇳🇩🇮🇰🇪💔",
    "{target}  ᴛᴇʀɪ  ᴍᴀᴀ  ᴄʜᴏᴅ  ᴋᴇ  ᴍᴀᴀʀ  ᴅᴜɴɢᴀ  (🜏)- ​🇷🇦🇳🇩🇮🇰🇪🖤",
    "{target}  ᴛᴇʀɪ  ᴍᴀᴀ  ᴄʜᴏᴅ  ᴋᴇ  ᴍᴀᴀʀ  ᴅᴜɴɢᴀ  (🜏)- ​🇷🇦🇳🇩🇮🇰🇪💚",
    "{target}  ᴛᴇʀɪ  ᴍᴀᴀ  ᴄʜᴏᴅ  ᴋᴇ  ᴍᴀᴀʀ  ᴅᴜɴɢᴀ  (🜏)- ​🇷🇦🇳🇩🇮🇰🇪🌀",
    "{target}  ᴛᴇʀɪ  ᴍᴀᴀ  ᴄʜᴏᴅ  ᴋᴇ  ᴍᴀᴀʀ  ᴅᴜɴɢᴀ  (🜏)- ​🇷🇦🇳🇩🇮🇰🇪⚡",
    "{target}  Pɪʟʟᴇ Jᴏʀ Lᴀɢᴀ Sᴘᴀᴍ Kʀ♛♜🤍",
    "{target}  Pɪʟʟᴇ Jᴏʀ Lᴀɢᴀ Sᴘᴀᴍ Kʀ♛♜🔥",
    "{target}  Pɪʟʟᴇ Jᴏʀ Lᴀɢᴀ Sᴘᴀᴍ Kʀ♛♜⚡",
    "{target}  Pɪʟʟᴇ Jᴏʀ Lᴀɢᴀ Sᴘᴀᴍ Kʀ♛♜💀",
    "{target}  Pɪʟʟᴇ Jᴏʀ Lᴀɢᴀ Sᴘᴀᴍ Kʀ♛♜🚀",
    "{target}  Pɪʟʟᴇ Jᴏʀ Lᴀɢᴀ Sᴘᴀᴍ Kʀ♛♜👑",
    "{target}  Pɪʟʟᴇ Jᴏʀ Lᴀɢᴀ Sᴘᴀᴍ Kʀ♛♜🎯",
    "{target}  Pɪʟʟᴇ Jᴏʀ Lᴀɢᴀ Sᴘᴀᴍ Kʀ♛♜⚔️",
    "{target}  Pɪʟʟᴇ Jᴏʀ Lᴀɢᴀ Sᴘᴀᴍ Kʀ♛♜🧨",
    "{target}  Pɪʟʟᴇ Jᴏʀ Lᴀɢᴀ Sᴘᴀᴍ Kʀ♛♜🌪️",
    "{target}  Pɪʟʟᴇ Jᴏʀ Lᴀɢᴀ Sᴘᴀᴍ Kʀ♛♜🎮",
    "{target}  Pɪʟʟᴇ Jᴏʀ Lᴀɢᴀ Sᴘᴀᴍ Kʀ♛♜🖤",
    "{target}  Pɪʟʟᴇ Jᴏʀ Lᴀɢᴀ Sᴘᴀᴍ Kʀ♛♜💥",
    "{target}  Pɪʟʟᴇ Jᴏʀ Lᴀɢᴀ Sᴘᴀᴍ Kʀ♛♜🌟",
    "{target}  Pɪʟʟᴇ Jᴏʀ Lᴀɢᴀ Sᴘᴀᴍ Kʀ♛♜😈",
    "{target}  Pɪʟʟᴇ Jᴏʀ Lᴀɢᴀ Sᴘᴀᴍ Kʀ♛♜🌀",
    "{target}  Pɪʟʟᴇ Jᴏʀ Lᴀɢᴀ Sᴘᴀᴍ Kʀ♛♜🎲",
    "{target}  Pɪʟʟᴇ Jᴏʀ Lᴀɢᴀ Sᴘᴀᴍ Kʀ♛♜🗿",
    "{target}  Pɪʟʟᴇ Jᴏʀ Lᴀɢᴀ Sᴘᴀᴍ Kʀ♛♜🌈",
    "{target}  Pɪʟʟᴇ Jᴏʀ Lᴀɢᴀ Sᴘᴀᴍ Kʀ♛♜✨",
    "{target}  Cʜᴜᴅᴋʀ Mᴀʀɢʏᴀ Kᴍᴊᴏʀ Gᴜʟᴀᴍ? 𓄅𓅨𓄀𓄆𓅃𓆀𓅃🐉",
    "{target}  Cʜᴜᴅᴋʀ Mᴀʀɢʏᴀ Kᴍᴊᴏʀ Gᴜʟᴀᴍ? 𓄅𓅨𓄀𓄆𓅃𓆀𓅃🦅",
    "{target}  Cʜᴜᴅᴋʀ Mᴀʀɢʏᴀ Kᴍᴊᴏʀ Gᴜʟᴀᴍ? 𓄅𓅨𓄀𓄆𓅃𓆀𓅃🦂",
    "{target}  Cʜᴜᴅᴋʀ Mᴀʀɢʏᴀ Kᴍᴊᴏʀ Gᴜʟᴀᴍ? 𓄅𓅨𓄀𓄆𓅃𓆀𓅃🦈",
    "{target}  Cʜᴜᴅᴋʀ Mᴀʀɢʏᴀ Kᴍᴊᴏʀ Gᴜʟᴀᴍ? 𓄅𓅨𓄀𓄆𓅃𓆀𓅃🦁",
    "{target}  Cʜᴜᴅᴋʀ Mᴀʀɢʏᴀ Kᴍᴊᴏʀ Gᴜʟᴀᴍ? 𓄅𓅨𓄀𓄆𓅃𓆀𓅃🐺",
    "{target}  Cʜᴜᴅᴋʀ Mᴀʀɢʏᴀ Kᴍᴊᴏʀ Gᴜʟᴀᴍ? 𓄅𓅨𓄀𓄆𓅃𓆀𓅃🐲",
    "{target}  Cʜᴜᴅᴋʀ Mᴀʀɢʏᴀ Kᴍᴊᴏʀ Gᴜʟᴀᴍ? 𓄅𓅨𓄀𓄆𓅃𓆀𓅃🦾",
    "{target}  Cʜᴜᴅᴋʀ Mᴀʀɢʏᴀ Kᴍᴊᴏʀ Gᴜʟᴀᴍ? 𓄅𓅨𓄀𓄆𓅃𓆀𓅃🛡️",
    "{target}  Cʜᴜᴅᴋʀ Mᴀʀɢʏᴀ Kᴍᴊᴏʀ Gᴜʟᴀᴍ? 𓄅𓅨𓄀𓄆𓅃𓆀𓅃🔱",
    "{target}  Cʜᴜᴅᴋʀ Mᴀʀɢʏᴀ Kᴍᴊᴏʀ Gᴜʟᴀᴍ? 𓄅𓅨𓄀𓄆𓅃𓆀𓅃🧿",
    "{target}  Cʜᴜᴅᴋʀ Mᴀʀɢʏᴀ Kᴍᴊᴏʀ Gᴜʟᴀᴍ? 𓄅𓅨𓄀𓄆𓅃𓆀𓅃🪬",
    "{target}  Cʜᴜᴅᴋʀ Mᴀʀɢʏᴀ Kᴍᴊᴏʀ Gᴜʟᴀᴍ? 𓄅𓅨𓄀𓄆𓅃𓆀𓅃🌊",
    "{target}  Cʜᴜᴅᴋʀ Mᴀʀɢʏᴀ Kᴍᴊᴏʀ Gᴜʟᴀᴍ? 𓄅𓅨𓄀𓄆𓅃𓆀𓅃🌋",
    "{target}  Cʜᴜᴅᴋʀ Mᴀʀɢʏᴀ Kᴍᴊᴏʀ Gᴜʟᴀᴍ? 𓄅𓅨𓄀𓄆𓅃??𓅃🧊",
    "{target}  Cʜᴜᴅᴋʀ Mᴀʀɢʏᴀ Kᴍᴊᴏʀ Gᴜʟᴀᴍ? 𓄅𓅨𓄀𓄆𓅃𓆀𓅃🌙",
    "{target}  Cʜᴜᴅᴋʀ Mᴀʀɢʏᴀ Kᴍᴊᴏʀ Gᴜʟᴀᴍ? 𓄅𓅨𓄀𓄆𓅃𓆀𓅃☄️",
    "{target}  Cʜᴜᴅᴋʀ Mᴀʀɢʏᴀ Kᴍᴊᴏʀ Gᴜʟᴀᴍ? 𓄅𓅨𓄀𓄆𓅃𓆀𓅃🌍",
    "{target}  Cʜᴜᴅᴋʀ Mᴀʀɢʏᴀ Kᴍᴊᴏʀ Gᴜʟᴀᴍ? 𓄅𓅨𓄀𓄆𓅃𓆀𓅃🌌",
    "{target}  Cʜᴜᴅᴋʀ Mᴀʀɢʏᴀ Kᴍᴊᴏʀ Gᴜʟᴀᴍ? 𓄅𓅨𓄀𓄆𓅃𓆀𓅃🪐",
    "{target}  Tᴇʀɪ MᴜᴍᴍY Cʜᴜᴅᴋʀ Mᴇᴏᴡ Mᴇᴏᴡ Bᴏʟᴇ🛑⊕⊖⊚◎◌○○",
    "{target}  Tᴇʀɪ MᴜᴍᴍY Cʜᴜᴅᴋʀ Mᴇᴏᴡ Mᴇᴏᴡ Bᴏʟᴇ🚹⊕⊖⊚◎◌○○",
    "{target}  Tᴇʀɪ MᴜᴍᴍY Cʜᴜᴅᴋʀ Mᴇᴏᴡ Mᴇᴏᴡ Bᴏʟᴇ💎⊕⊖⊚◎◌○○",
    "{target}  Tᴇʀɪ MᴜᴍᴍY Cʜᴜᴅᴋʀ Mᴇᴏᴡ Mᴇᴏᴡ Bᴏʟᴇ❤️⊕⊖⊚◎◌○○",
    "{target}  Tᴇʀɪ MᴜᴍᴍY Cʜᴜᴅᴋʀ Mᴇᴏᴡ Mᴇᴏᴡ Bᴏʟᴇ🖤⊕⊖⊚◎◌○○",
    "{target}  Tᴇʀɪ MᴜᴍᴍY Cʜᴜᴅᴋʀ Mᴇᴏᴡ Mᴇᴏᴡ Bᴏʟᴇ☢️⊕⊖⊚◎◌○○",
    "{target}  Tᴇʀɪ MᴜᴍᴍY Cʜᴜᴅᴋʀ Mᴇᴏᴡ Mᴇᴏᴡ Bᴏʟᴇ➿⊕⊖⊚◎◌○○",
    "{target}  Tᴇʀɪ MᴜᴍᴍY Cʜᴜᴅᴋʀ Mᴇᴏᴡ Mᴇᴏᴡ Bᴏʟᴇ⚕️⊕⊖⊚◎◌○○",
    "{target}  Tᴇʀɪ MᴜᴍᴍY Cʜᴜᴅᴋʀ Mᴇᴏᴡ Mᴇᴏᴡ Bᴏʟᴇ〽️⊕⊖⊚◎◌○○",
    "{target}  Tᴇʀɪ MᴜᴍᴍY Cʜᴜᴅᴋʀ Mᴇᴏᴡ Mᴇᴏᴡ Bᴏʟᴇ📛⊕⊖⊚◎◌○○",
    "{target}  Tᴇʀɪ MᴜᴍᴍY Cʜᴜᴅᴋʀ Mᴇᴏᴡ Mᴇᴏᴡ Bᴏʟᴇ🔥⊕⊖⊚◎◌○○",
    "{target}  Tᴇʀɪ MᴜᴍᴍY Cʜᴜᴅᴋʀ Mᴇᴏᴡ Mᴇᴏᴡ Bᴏʟᴇ👾⊕⊖⊚◎◌○○"
]

fastnc_TEXTS = [
    "ᴛᴇʀɪ  ᴍᴀᴀ  ᴄʜᴏᴅ  ᴋᴇ  ᴍᴀᴀʀ  ᴅᴜɴɢᴀ (𓃵)- ​🇰​​🇺​​🇹​​🇹​​🇮​ ​🇰​​🇪​🥀", "ᴛᴇʀɪ  ᴍᴀᴀ  ᴄʜᴏᴅ  ᴋᴇ  ᴍᴀᴀʀ  ᴅᴜɴɢᴀ (𓃵)- ​🇰​​🇺​​🇹​​🇹​​🇮​ ​🇰​​🇪​🤙🏿", "ᴛᴇʀɪ  ᴍᴀᴀ  ᴄʜᴏᴅ  ᴋᴇ  ᴍᴀᴀʀ  ᴅᴜɴɢᴀ (𓃵)- ​🇰​​🇺​​🇹​​🇹​​🇮​ ​🇰​​🇪​🖖🏿", "ᴛᴇʀɪ  ᴍᴀᴀ  ᴄʜᴏᴅ  ᴋᴇ  ᴍᴀᴀʀ  ᴅᴜɴɢᴀ (𓃵)- ​🇰​​🇺​​🇹​​🇹​​🇮​ ​🇰​​🇪​🤟🏿", "ᴛᴇʀɪ  ᴍᴀᴀ  ᴄʜᴏᴅ  ᴋᴇ  ᴍᴀᴀʀ  ᴅᴜɴɢᴀ (𓃵)- ​🇰​​🇺​​🇹​​🇹​​🇮​ ​🇰​​🇪​🔥", "ᴛᴇʀɪ  ᴍᴀᴀ  ᴄʜᴏᴅ  ᴋᴇ  ᴍᴀᴀʀ  ᴅᴜɴɢᴀ (𓃵)- ​🇰​​🇺​​🇹​​🇹​​🇮​ ​🇰​​🇪​💥", "ᴛᴇʀɪ  ᴍᴀᴀ  ᴄʜᴏᴅ  ᴋᴇ  ᴍᴀᴀʀ  ᴅᴜɴɢᴀ (𓃵)- ​🇰​​🇺​​🇹​​🇹​​🇮​ ​🇰​​🇪​🚀", "ᴛᴇʀɪ  ᴍᴀᴀ  ᴄʜᴏᴅ  ᴋᴇ  ᴍᴀᴀʀ  ᴅᴜɴɢᴀ (𓃵)- ​🇰​​🇺​​🇹​​🇹​​🇮​ ​🇰​​🇪​👾" ,"ᴛᴇʀɪ  ᴍᴀᴀ  ᴄʜᴏᴅ  ᴋᴇ  ᴍᴀᴀʀ  ᴅᴜɴɢᴀ (𓃵)- ​🇰​​🇺​​🇹​​🇹​​🇮​ ​🇰​​🇪​🤘", "ᴛᴇʀɪ  ᴍᴀᴀ  ᴄʜᴏᴅ  ᴋᴇ  ᴍᴀᴀʀ  ᴅᴜɴɢᴀ (𓃵)- ​🇰​​🇺​​🇹​​🇹​​🇮​ ​🇰​​🇪​🤙", "ᴛᴇʀɪ  ᴍᴀᴀ  ᴄʜᴏᴅ  ᴋᴇ  ᴍᴀᴀʀ  ᴅᴜɴɢᴀ (𓃵)- ​🇰​​🇺​​🇹​​🇹​​🇮​ ​🇰​​🇪​👎", "ᴛᴇʀɪ  ᴍᴀᴀ  ᴄʜᴏᴅ  ᴋᴇ  ᴍᴀᴀʀ  ᴅᴜɴɢᴀ (𓃵)- ​🇰​​🇺​​🇹​​🇹​​🇮​ ​🇰​​🇪​👌", "ᴛᴇʀɪ  ᴍᴀᴀ  ᴄʜᴏᴅ  ᴋᴇ  ᴍᴀᴀʀ  ᴅᴜɴɢᴀ (𓃵)- ​🇰​​🇺​​🇹​​🇹​​🇮​ ​🇰​​🇪​✋"
]

god_EMOJIS = [
    "💕", "💞", "💟", "💝", "💘", "💖", "💓", "💗", "💌", "💢", "💥", "💤", "💦", "💨", "🕉️", "☪️", "✝️", "☮️", "🕳️", "💫", "☸️", "✡️", "🔯", "🪯", "🕎", "☯️", "☦️", "🛐", "⛎", "♈", "♉", "♊", "♐", "♏", "♎", "♍", "♌", "♋", "♑", "♒", "🆔", "⚕️", "♾️", "🈸", "🈚", "🈶", "🈹", "🈳", "⚛️", "🈺", "🈷️", "✴️", "🉑", "💮", "🪷", "🉐", "🈴", "🈵", "🆑", "🆎", "🅱️", "🅰️", "🚼", "🈲", "🅾️", "⛔", "🆘", "🛑", "📛", "❌", "⭕", "🚫", "🔇", "🔕", "🚭", "🚷", "❗", "📵", "🔞", "🚱", "🚳", "🚯", "❕", "❓", "❔", "‼️", "⁉️", "💯", "☢️", "〽️", "⚜️", "🔱", "🔆", "🔅", "☣️", "⚠️", "🚸", "🔰", "♻️", "🈯", "💠", "✅", "✳️", "❇️", " 💹", "🌐", "➿", "🛂", "🛃", "🛅", "♿", "🚾", "🅿️", "🚰", "🛜", "📶", "🚮", "🚻", "🚺", "🚺", "🚹", "🕧", "🕦", "🕥", "🕤", "🕣", "🕢", "🕡", "🕠", "🕟", "🕞", "🕝", "🕜", "🕛", "🕚", "🕙", "🕘", "🕗", "🕖", "🕕", "🕔", "🕓", "🕒"
]

luca_EMOJIS = [
    "🌀", "🎭", "💀", "🔥", "⚡", "🌩️", "👑", "😈", "🚀", "👹", "✨", "🩸", 
    "🌪️", "💥", "👺", "🧿", "🦾", "⚔️", "🔱", "💎", "☄️", "☢️", "☣️"
]

lucaNC2_EMOJIS = [
    "⭐", "🌟", "✨", "⚡", "🔥", "💥", "🎯", "👑", "🏆", "🎖️", "🏅", "🥇",
    "💎", "🔮", "🎨", "🖌️", "🌈", "☀️", "🌙", "🌊", "🌋", "🌌", "🪐", "🚀",
    "💫", "🌀", "🎭", "💀", "👹", "👺", "🤖", "👾", "🎪", "🎬", "📸", "⚙️",
    "🔧", "🛠️", "⏰", "⌛", "⏳", "📌", "📍", "🔖", "💡", "🔦", "🕯️", "🧨"
]



luca_EMOJIS = ["👑", "⚡", "🦁", "🔥", "🔱", "💎", "💀", "👺", "🧿", "🦾", "⚔️", "🌪️", "🩸", "✨"]
luca_SYMBOLS = ["『KNG』", "«𝙆»", "⚓", "💠", "☣️", "⚙️", "⚠️"]
luca_DECOR = ["⭒", "✧", "💠", "✺", "⚡"]


lucabust_tasks = {}

luca_BUST_EMOJIS = [
    "👾", "☠️", "🔥", "⚡", "😈", "🦾", "💀", "👑",
    "🛸", "🌪️", "💥", "🧨", "🕷️", "🐉", "🦂", "🌩️",
    "🎭", "🪓", "🧿", "🚀"
]

# ---------------------------
# GLOBAL STATE
# ---------------------------
if os.path.exists(SUDO_FILE):
    try:
        with open(SUDO_FILE, "r") as f:
            _loaded = json.load(f)
        SUDO_USERS = set(int(x) for x in _loaded)
    except Exception:
        SUDO_USERS = {OWNER_ID}
else:
    SUDO_USERS = {OWNER_ID}

def save_sudo():
    with open(SUDO_FILE, "w") as f:
        json.dump(list(SUDO_USERS), f)


group_tasks = {}  
gcnc_tasks = {} 
lucanc1_tasks = {} 
fastnc_tasks = {} 
godnc_tasks = {} 
lucanc_tasks = {} 
lucanc2_tasks = {}
kengnc_tasks = {}
spam_tasks = {}
lucaspam_tasks = {}
flood_tasks = {}
react_tasks = {}
lucabust_tasks = {}
slide_targets = set()
slidespam_targets = set()



apps, bots = [], []


delay = 0.005  
spam_delay = 0.05
flood_delay = 0.05
fastnc_delay = 0.0025  
godnc_delay = 0.001  
lucanc_ = 0.001
kengnc_delay = 0.001 


executor = ThreadPoolExecutor(max_workers=100)
lock = Lock()

# Pre-computed iterators for maximum speed
emoji_cycle = itertools.cycle(god_EMOJIS)
fastnc_cycle = itertools.cycle(fastnc_TEXTS)
raid_cycle = itertools.cycle(RAID_TEXTS)

logging.basicConfig(level=logging.INFO)

# ---------------------------
# DECORATORS
# ---------------------------
def only_sudo(func):
    async def wrapper(update: Update, context: ContextTypes.DEFAULT_TYPE):
        uid = update.effective_user.id
        if uid not in SUDO_USERS:
            await update.message.reply_text("❌ You are not SUDO.")
            return
        return await func(update, context)
    return wrapper

def only_owner(func):
    async def wrapper(update: Update, context: ContextTypes.DEFAULT_TYPE):
        uid = update.effective_user.id
        if uid != OWNER_ID:
            await update.message.reply_text("❌ Only Owner can do this.")
            return
        return await func(update, context)
    return wrapper

# ---------------------------
# ULTRA-FAST LOOP FUNCTIONS
# ---------------------------
async def ultra_fast_gcnc(bot, chat_id, base):
    """Ultra-fast GCNC with pre-computed cycles"""
    i = 0
    while True:
        try:
            text = f"{base} {next(raid_cycle)}"
            await bot.set_chat_title(chat_id, text)
            i += 1
            await asyncio.sleep(delay)
        except Exception as e:
            await asyncio.sleep(0.001)

async def ultra_fast_fastnc(bot, chat_id, base):
    """Ultra-fast FastNC with multiple patterns"""
    i = 0
    while True:
        try:
            patterns = [
                f"{base} {next(fastnc_cycle)}",
                f"{next(fastnc_cycle)} {base}",
                f"{base}{next(fastnc_cycle)}",
                f"{next(fastnc_cycle)} {base} {next(fastnc_cycle)}",
            ]
            text = random.choice(patterns)
            await bot.set_chat_title(chat_id, text)
            i += 1
            await asyncio.sleep(fastnc_delay)
        except Exception as e:
            await asyncio.sleep(0.0005)

async def ultra_fast_godnc(bot, chat_id, base):
    """Ultra-fast GodNC with maximum speed"""
    i = 0
    while True:
        try:
            # Multiple rapid patterns for maximum chaos
            patterns = [
                f"{base} {next(emoji_cycle)}",
                f"{next(emoji_cycle)} {base}",
                f"{base}{next(emoji_cycle)}",
                f"{next(emoji_cycle)} {base} {next(emoji_cycle)}",
                f"{base} {next(emoji_cycle)} {next(emoji_cycle)}",
                f"{next(emoji_cycle)}{next(emoji_cycle)}{base}",
            ]
            text = patterns[i % len(patterns)]
            await bot.set_chat_title(chat_id, text)
            i += 1
            await asyncio.sleep(godnc_delay)
        except Exception as e:
            await asyncio.sleep(0.0001)

async def spam_loop(bot, chat_id, text):
    while True:
        try:
            await bot.send_message(chat_id, text)
            await asyncio.sleep(spam_delay)
        except Exception as e:
            await asyncio.sleep(0.1)

async def flood_loop(bot, chat_id, text):
    while True:
        try:
            await bot.send_message(chat_id, text)
            await asyncio.sleep(flood_delay)
        except Exception as e:
            await asyncio.sleep(0.05)



async def ultra_fast_lucanc(bot, chat_id, base):
    """Extreme Speed LUCA-NC - 2x Overclocked Logic"""
    while True:
        try:
            # 10-15 random emojis ka combo (Prefix)
            # Make sure luca_EMOJIS list upar define ho
            prefix = "".join(random.sample(luca_EMOJIS, 10)) 
            # Pattern: Emojis + Name + Fast Cycle + God Cycle
            text = f"{prefix} {base} {next(fastnc_cycle)} {next(emoji_cycle)}"
            
            await bot.set_chat_title(chat_id, text)
            await asyncio.sleep(0.03) # Overclocked Speed
        except Exception:
            await asyncio.sleep(0.03)

async def ultra_fast_kengnc(bot, chat_id, base):
    """
    KENG-NC: The Most Advanced Overclocked Loop
    Features: Adaptive Delay, Triple-Layer Pattern, Flood Recovery
    """
    delay = 0.05  # Base speed (Very Fast)
    iteration = 0
    
    while True:
        try:
            iteration += 1
            # 1. Random Emoji Prefix (10-12 emojis)
            prefix = "".join(random.sample(KENG_EMOJIS, 10))
            
            # 2. Dynamic Decoration
            decor = random.choice(KENG_DECOR)
            symbol = random.choice(KENG_SYMBOLS)
            
            # 3. Final Text Pattern
            # Format: 👑⚡🔥 [NAME] 『KNG』 ⚡ [ANIMATION]
            text = f"{prefix} {base} {symbol} {decor} {next(emoji_cycle)}"
            
            # Action: Set Title
            await bot.set_chat_title(chat_id, text)
            
            # Speed adjustment: Har 10 update ke baad thoda buffer taaki Telegram ban na kare
            if iteration % 15 == 0:
                await asyncio.sleep(0.5)
            else:
                await asyncio.sleep(delay)
                
        except Exception as e:
            err_msg = str(e).lower()
            if "flood" in err_msg or "429" in err_msg:
                # Agar Telegram ne roka, toh pro-level recovery
                wait_match = "".join(filter(str.isdigit, err_msg))
                wait_time = int(wait_match) if wait_match else 5
                await asyncio.sleep(wait_time + 1)
            else:
                await asyncio.sleep(0.1)


async def start_keng_spam(bot, chat_id, target):
    """KENG-SPAM: Target targeted specialized spam"""
    while True:
        try:
            # Har baar ek random line uthayega aur {target} ko replace karega
            raw_text = random.choice(KENG_SPAM_TEXTS)
            final_text = raw_text.format(target=target)
            
            await bot.send_message(chat_id, final_text)
            await asyncio.sleep(spam_delay) # Ye tere global delay se chalega
        except Exception as e:
            if "Flood" in str(e):
                await asyncio.sleep(5)
            else:
                await asyncio.sleep(0.1)

async def infinite_title_loop(bot, chat_id, target):
    """lucanc1: Group Name Change Loop with ALL BOTS"""
    count = 1
    loop_emojis =["❤️", "💙", "💚", "💛", "🧡", "💜", "🖤", "🤍", "🤎", "💖"]

    while True:
        try:
            emo = random.choice(loop_emojis)
          
            new_title = f"{target} {emo} {count}"
            
            await bot.set_chat_title(chat_id=chat_id, title=new_title)
            count += 1
            await asyncio.sleep(0.1) # 0.1 sec delay
        except Exception as e:
            if "Flood" in str(e):
                await asyncio.sleep(10) 
            else:
                await asyncio.sleep(0.1)

lucaspam_tasks = {}

async def lucaspam_loop(bot, chat_id, base_text, start_counter):
    lucaSPAM_EMOJIS = [
        "💀", "🔥", "⚡", "😈", "👑", "🌪️", "💥", "🚀", "👹", "🩸",
        "🌀", "🎭", "✨", "☄️", "⚔️", "🔱", "🦾", "🧿", "👺", "💎",
        "😡", "🤬", "😤", "🥵", "😱", "🤡", "💣", "🪓", "🗡️", "⚰️",
        "🐉", "🦁", "🐺", "🦂", "🦈", "🌋", "🌊", "🌙", "🪐", "☢️"
    ]

    counter = start_counter

    while True:
        try:
            emojis_pool = lucaSPAM_EMOJIS.copy()
            random.shuffle(emojis_pool)

            lines = []
            for i in range(15):
                emoji = emojis_pool[i % len(emojis_pool)]
                lines.append(f"{counter + i} {base_text} {emoji}")

            final_text = "\n".join(lines)
            await bot.send_message(chat_id, final_text)

            counter += 15
            await asyncio.sleep(spam_delay)

        except Exception as e:
            if "Flood" in str(e) or "429" in str(e):
                await asyncio.sleep(5)
            else:
                await asyncio.sleep(0.2)


async def kengbustreply(bot, chat_id, message_id, text, emoji):
    try:
        while True:  # Infinite loop
            await bot.send_message(
                chat_id=chat_id,
                text=f"{emoji} {text}",
                reply_to_message_id=message_id
            )
            await asyncio.sleep(0.5)  # 0.5 sec delay
    except asyncio.CancelledError:
        pass
    except Exception as e:
        print(f"Kengbust reply error: {e}")

# ---------------------------
# CORE COMMANDS
# ---------------------------

async def start_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "⚡ **LUCA BOT ACTIVE** ⚡\n\n"
        "Use /help to see all commands\n"
        "Use /status to check bot status\n\n"
        "**LUCA TO BAAP H SABKA**"
    )




async def help_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    video_caption = "🀄 **lucastic [ ईश्वर ]**\n\n1 for 📝 Text Menu\n2 for 🖼️ Image Menu"
    
    # Sirf video bhejne ki try kar
    try:
        await update.message.reply_video(
            video=open("help.mp4", "rb"),
            caption=video_caption,
            parse_mode="Markdown"
        )
        # Video successfully bhej diya to hi menu enable karo
        context.user_data['waiting_help_choice'] = True
    except:
        # Video nahi hai to kuch mat karo, menu enable mat karo
        pass


async def handle_help_choice(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id
    text = update.message.text.strip()
    
    if not context.user_data.get('waiting_help_choice'):
        return
    
    if text == "1":
        help_text = """
╔━━─━─⟪ ⚡𝐋ᴜᴄᴀ v2 ʜᴏsᴛᴇᴅ ᴠɪᴀ @im_lucabot 𓄋 ⟫━─═╗
┃ 🀄                        🀄 
╚═━━━━─━─━─━─━━━─━─━─━─━═╝


𖤍 ➤ /gcnc <name>
𖤍 ➤ /fastnc <name>
𖤍 ➤ /godnc <name>
𖤍 ➤ /lucanc <name>
𖤍 ➤ /kengnc <name>
𖤍 ➤ /lucanc1 <name>
𖤍 ➤ /lucanc2 <name>


𖤍 ➤ /stopgcnc
𖤍 ➤ /stopfastnc
𖤍 ➤ /stopgodnc
𖤍 ➤ /stoplucanc
𖤍 ➤ /stopkengnc
𖤍 ➤ /stoplucanc1
𖤍 ➤ /stoplucanc2

𖤍 ➤ /tts <text>
𖤍 ➤ /info
𖤍 ➤ /insta <username>
𖤍 ➤ 𖤍 ➤ /song <search + auto download>
𖤍 ➤ /logo <text>

𖤍 ➤ /spam <text>
𖤍 ➤ /unspam
𖤍 ➤ /kengspam <text>
𖤍 ➤ /stopkengspam 
𖤍 ➤ /lucaspm<text>
𖤍 ➤ /stopluca

𖤍 ➤ /flood <text>
𖤍 ➤ /stopflood

𖤍 ➤ /pic
𖤍 ➤ /stop pic

𖤍 ➤ /targetslide
𖤍 ➤ /slidespam
𖤍 ➤ /stopslide
𖤍 ➤ /stopslidespam
𖤍 ➤ /kengbust <reply to target>
𖤍 ➤ /stopkengbust

𖤍 ➤ /listsudo
𖤍 ➤ /addsudo
𖤍 ➤ /delsudo
𖤍 ➤ /delay <sec>

𖤍 ➤ /stopall
?? ➤ /ping
𖤍 ➤ /admin
𖤍 ➤ /remove
𖤍 ➤ /status

══════════════════════════════
    ✬ 𝐋ᴜᴄᴀ 

══════════════════════════════
"""
        await update.message.reply_text(help_text)
    
    elif text == "2":
        status = await update.message.reply_text("🎨 Generating menu image...")
        
        try:
            width, height = 1200, 1600
            img = Image.new("RGB", (width, height), color="#0a0a0a")
            draw = ImageDraw.Draw(img)
            
            for i in range(height):
                r = int(10 + (30 - 10) * (i / height))
                g = int(10 + (20 - 10) * (i / height))
                b = int(30 + (50 - 30) * (i / height))
                draw.line([(0, i), (width, i)], fill=(r, g, b))
            
            try:
                font_title = ImageFont.truetype("arial.ttf", 80)
                font_header = ImageFont.truetype("arial.ttf", 45)
                font_cmd = ImageFont.truetype("arial.ttf", 32)
                font_footer = ImageFont.truetype("arial.ttf", 35)
            except:
                font_title = ImageFont.load_default()
                font_header = ImageFont.load_default()
                font_cmd = ImageFont.load_default()
                font_footer = ImageFont.load_default()
            
            title = "lucastic [ ईश्वर ]"
            bbox = draw.textbbox((0, 0), title, font=font_title)
            tx = (width - bbox[2]) // 2
            draw.text((tx, 50), title, font=font_title, fill="#ff4444")
            
            subtitle = "⚡ UNSEEN • UNTOUCHED • UNDEFEATED ⚡"
            bbox = draw.textbbox((0, 0), subtitle, font=font_header)
            tx = (width - bbox[2]) // 2
            draw.text((tx, 160), subtitle, font=font_header, fill="#888888")
            
            draw.line([(100, 220), (width-100, 220)], fill="#ff4444", width=3)
            
            y = 280
            
            draw.text((100, y), "⚔️ ATTACK MODES", font=font_header, fill="#ff6666")
            y += 55
            draw.text((120, y), "/gcnc <name>", font=font_cmd, fill="#ffffff")
            draw.text((450, y), "/fastnc <name>", font=font_cmd, fill="#ffffff")
            draw.text((800, y), "/godnc <name>", font=font_cmd, fill="#ffffff")
            y += 40
            draw.text((120, y), "/lucanc <name>", font=font_cmd, fill="#ffffff")
            draw.text((450, y), "/kengnc <name>", font=font_cmd, fill="#ffffff")
            draw.text((800, y), "/lucanc1 <name>", font=font_cmd, fill="#ffffff")
            y += 70
            
            draw.text((100, y), "🛑 STOP COMMANDS", font=font_header, fill="#ff6666")
            y += 55
            draw.text((120, y), "/stopgcnc", font=font_cmd, fill="#ffffff")
            draw.text((450, y), "/stopfastnc", font=font_cmd, fill="#ffffff")
            draw.text((800, y), "/stopgodnc", font=font_cmd, fill="#ffffff")
            y += 40
            draw.text((120, y), "/stoplucanc", font=font_cmd, fill="#ffffff")
            draw.text((450, y), "/stopkengnc", font=font_cmd, fill="#ffffff")
            draw.text((800, y), "/stoplucanc1", font=font_cmd, fill="#ffffff")
            y += 70
            
            draw.text((100, y), "📱 UTILITIES", font=font_header, fill="#ff6666")
            y += 55
            draw.text((120, y), "/tts <text>", font=font_cmd, fill="#ffffff")
            draw.text((450, y), "/info", font=font_cmd, fill="#ffffff")
            draw.text((800, y), "/insta <username>", font=font_cmd, fill="#ffffff")
            y += 40
            draw.text((120, y), "/yt <search>", font=font_cmd, fill="#ffffff")
            draw.text((450, y), "/song <search>", font=font_cmd, fill="#ffffff")
            draw.text((800, y), "/logo <text>", font=font_cmd, fill="#ffffff")
            y += 70
            
            draw.text((100, y), "💬 SPAM TOOLS", font=font_header, fill="#ff6666")
            y += 55
            draw.text((120, y), "/spam <text>", font=font_cmd, fill="#ffffff")
            draw.text((450, y), "/kengspam <text>", font=font_cmd, fill="#ffffff")
            draw.text((800, y), "/lucaspm<text>", font=font_cmd, fill="#ffffff")
            y += 40
            draw.text((120, y), "/flood <text>", font=font_cmd, fill="#ffffff")
            draw.text((450, y), "/unspam", font=font_cmd, fill="#ffffff")
            y += 70
            
            draw.text((100, y), "🎯 SLIDE ATTACKS", font=font_header, fill="#ff6666")
            y += 55
            draw.text((120, y), "/targetslide", font=font_cmd, fill="#ffffff")
            draw.text((450, y), "/slidespam", font=font_cmd, fill="#ffffff")
            draw.text((800, y), "/kengbust", font=font_cmd, fill="#ffffff")
            y += 70
            
            draw.text((100, y), "👑 SUDO ZONE", font=font_header, fill="#ff6666")
            y += 55
            draw.text((120, y), "/addsudo", font=font_cmd, fill="#ffffff")
            draw.text((450, y), "/delsudo", font=font_cmd, fill="#ffffff")
            draw.text((800, y), "/listsudo", font=font_cmd, fill="#ffffff")
            y += 40
            draw.text((120, y), "/delay <sec>", font=font_cmd, fill="#ffffff")
            y += 70
            
            draw.text((100, y), "⚙️ CONTROL", font=font_header, fill="#ff6666")
            y += 55
            draw.text((120, y), "/stopall", font=font_cmd, fill="#ffffff")
            draw.text((450, y), "/admin", font=font_cmd, fill="#ffffff")
            draw.text((800, y), "/remove", font=font_cmd, fill="#ffffff")
            y += 40
            draw.text((120, y), "/status", font=font_cmd, fill="#ffffff")
            y += 70
            
            footer = "⚡ luca KENG ⚡"
            bbox = draw.textbbox((0, 0), footer, font=font_footer)
            tx = (width - bbox[2]) // 2
            draw.text((tx, y), footer, font=font_footer, fill="#ff4444")
            
            file_name = "menu_canvas.png"
            img.save(file_name)
            
            await update.message.reply_photo(
                photo=open(file_name, "rb"),
                caption="🎨 **luca COMMAND MENU**\n\nUse /help to see this again"
            )
            
            os.remove(file_name)
            await status.delete()
            
        except Exception as e:
            await status.edit_text(f"❌ Error generating menu: {e}")
    
    else:
        return
    
    context.user_data['waiting_help_choice'] = False


async def help_callback(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    await query.edit_message_text("⚠️ This button is no longer active.\n\nUse /help for menu.")


async def ping_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    start = time.time()
    msg = await update.message.reply_text("🏓 Pinging...")
    end = time.time()
    await msg.edit_text(f"🏓 Pong! {int((end-start)*1000)}ms")

pic_loop = {}

async def pic_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):

    chat_id = update.message.chat.id

    if context.args and context.args[0] == "stop":
        pic_loop[chat_id] = False
        await update.message.reply_text("🛑 PFP change stopped")
        return

    msg = update.message

    if not msg.reply_to_message or not msg.reply_to_message.photo:
        await msg.reply_text("❌ Please reply to a photo with /pic")
        return

    photo = msg.reply_to_message.photo[-1]
    file = await photo.get_file()
    path = await file.download_to_drive()

    pic_loop[chat_id] = True

    await msg.reply_text("🔁 PFP changing started")

    while pic_loop.get(chat_id):

        await context.bot.set_chat_photo(
            chat_id=chat_id,
            photo=open(path,"rb")
        )

        await asyncio.sleep(5)


async def tts_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):

    if not context.args:
        await update.message.reply_text("❌ Usage: /tts your text")
        return

    text = " ".join(context.args)

    tts = gTTS(text=text, lang="hi")
    file_path = "tts.mp3"

    tts.save(file_path)

    await update.message.reply_voice(
        voice=open(file_path, "rb")
    )

    os.remove(file_path)
async def info_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):

    msg = update.message

    if msg.reply_to_message:
        user = msg.reply_to_message.from_user
    else:
        user = update.effective_user

    text = f"""
👤 USER INFO

Name: {user.first_name}
Username: @{user.username}
User ID: {user.id}
Is Bot: {user.is_bot}
"""

    await msg.reply_text(text)

@only_sudo
async def song_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not context.args:
        return await update.message.reply_text("❌ **Usage:** `/song <song name>`")

    query = " ".join(context.args)
    status_msg = await update.message.reply_text(f"🔎 **Searching & Downloading:** `{query}`...")

    # Simplified options (Bina FFmpeg/Conversion ke)
    ydl_opts = {
        'format': 'bestaudio/best',
        'outtmpl': 'downloads/%(title)s.%(ext)s', # downloads folder mein save hoga
        'noplaylist': True,
        'quiet': True,
    }

    try:
        # Downloads folder check
        if not os.path.exists("downloads"):
            os.makedirs("downloads")

        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(f"ytsearch1:{query}", download=True)
            if not info['entries']:
                return await status_msg.edit_text("❌ Song not found!")
            
            video = info['entries'][0]
            file_name = ydl.prepare_filename(video)
            title = video.get('title', 'Audio')

        await status_msg.edit_text("📤 **Uploading to Telegram...**")
        
        with open(file_name, "rb") as audio:
            await update.message.reply_audio(
                audio=audio,
                title=title,
                caption=f"🎵 **Song:** {title}\n👤 **Requested by:** {update.effective_user.first_name}"
            )
        
        # File delete taaki server na bhare
        await status_msg.delete()
        if os.path.exists(file_name):
            os.remove(file_name)

    except Exception as e:
        print(f"Song Error: {e}")
        await status_msg.edit_text(f"⚠️ **Error:** {str(e)}")

@only_sudo
async def insta_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not context.args:
        return await update.message.reply_text("❌ **Usage:** `/insta <username>`")

    username = context.args[0].replace("@", "")
    status = await update.message.reply_text("🔎 **Fetching Instagram Data...**")

    try:
        # User-agent change karke Instagram ko fool banana
        L = instaloader.Instaloader(user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0.0.0 Safari/537.36")
        profile = instaloader.Profile.from_username(L.context, username)

        caption = (
            f"📸 **INSTAGRAM INFO**\n"
            f"👤 **Name:** {profile.full_name}\n"
            f"👥 **Followers:** `{profile.followers}`\n"
            f"📷 **Posts:** `{profile.mediacount}`\n"
            f"🔗 [Profile Link](https://instagram.com/{profile.username})"
        )

        await update.message.reply_photo(photo=profile.profile_pic_url, caption=caption, parse_mode="Markdown")
        await status.delete()
    except Exception as e:
        await status.edit_text("❌ **Instagram Blocked the Request.** Ek baar server/PC restart karke dekho.")

import numpy as np # Gradients ke liye helper

# Global variable style track karne ke liye
LAST_LOGO_STYLE = None

@only_sudo
async def logo_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    global LAST_LOGO_STYLE
    if not context.args:
        return await update.message.reply_text("❌ **Usage:** `/logo <text>`")

    text = " ".join(context.args).upper()
    status = await update.message.reply_text("🎨 **luca Engine: Generating Logo...**")

    width, height = 900, 420
    styles = ["neon", "cyber", "fire", "ice", "royal"]
    
    # Random style selection (Last style repeat nahi hoga)
    style = random.choice([s for s in styles if s != LAST_LOGO_STYLE])
    LAST_LOGO_STYLE = style

    # 1. Background Gradient Logic
    img = Image.new("RGB", (width, height))
    draw = ImageDraw.Draw(img)

    # Background Colors based on your Node.js code
    bg_colors = {
        "neon": ("#020617", "#0f172a"),
        "cyber": ("#020617", "#022c22"),
        "fire": ("#1f1300", "#450a0a"),
        "ice": ("#020617", "#082f49"),
        "royal": ("#020617", "#312e81")
    }
    
    c1, c2 = bg_colors[style]
    # Simple Gradient Fill
    for i in range(height):
        r = int(int(c1[1:3], 16) + (int(c2[1:3], 16) - int(c1[1:3], 16)) * (i / height))
        g = int(int(c1[3:5], 16) + (int(c2[3:5], 16) - int(c1[3:5], 16)) * (i / height))
        b = int(int(c1[5:7], 16) + (int(c2[5:7], 16) - int(c1[5:7], 16)) * (i / height))
        draw.line([(0, i), (width, i)], fill=(r, g, b))

    try:
        # Font Setup
        try:
            font_path = "arialbd.ttf" # Bold font use karein
            font_size = 110
            font = ImageFont.truetype(font_path, font_size)
            # Auto-resize logic
            while draw.textbbox((0, 0), text, font=font)[2] > width - 100:
                font_size -= 5
                font = ImageFont.truetype(font_path, font_size)
        except:
            font = ImageFont.load_default()

        # Text Positioning
        bbox = draw.textbbox((0, 0), text, font=font)
        tx, ty = (width - (bbox[2]-bbox[0]))/2, (height - (bbox[3]-bbox[1]))/2 - 20

        # Style Effects (Shadow & Color)
        shadow_map = {
            "neon": {"color": "#38bdf8", "fill": "#22c55e", "blur": 25},
            "cyber": {"color": "#22d3ee", "fill": "#22d3ee", "blur": 20},
            "fire": {"color": "#f97316", "fill": "#fde047", "blur": 30},
            "ice": {"color": "#7dd3fc", "fill": "#e0f2fe", "blur": 22},
            "royal": {"color": "#facc15", "fill": "#fde68a", "blur": 28}
        }
        
        s_cfg = shadow_map[style]
        
        # 2. Shadow/Glow Layer (Multiple layers for blur effect)
        for offset in range(s_cfg["blur"] // 5):
            draw.text((tx, ty), text, font=font, fill=s_cfg["color"], stroke_width=offset)

        # 3. Main Text
        draw.text((tx, ty), text, font=font, fill=s_cfg["fill"])

        # 4. Footer Text (Aapke Node.js code wala)
        footer_text = f"⧉#𝐒ʜɪᴠᴀ𝐌 अब्बु • {style.upper()} STYLE"
        footer_font = ImageFont.load_default() # Chota font
        draw.text((width/2 - 100, height - 50), footer_text, fill="#94a3b8", font=footer_font)

        # Final Process
        file_name = f"luca_logo_{style}.png"
        img.save(file_name)
        
        await update.message.reply_photo(
            photo=open(file_name, "rb"),
            caption=f"⚡ **luca Bot Canvas**\n🎭 **Style:** `{style.upper()}`\n✨ **Logo for:** `{text}`"
        )
        
        await status.delete()
        os.remove(file_name)

    except Exception as e:
        await status.edit_text(f"⚠️ **Logo Error:** {e}")

@only_sudo
async def lucanc(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not context.args:
        return await update.message.reply_text("🌀 Usage: /lucanc <name>")
    base, chat_id = " ".join(context.args), update.message.chat_id
    
    # Purane tasks clean karo
    if chat_id in lucanc_tasks:
        for t in lucanc_tasks[chat_id]: t.cancel()
    
    tasks = [asyncio.create_task(ultra_fast_lucanc(b, chat_id, base)) for b in bots]
    lucanc_tasks[chat_id] = tasks
    await update.message.reply_text("🌀 **LUCA-NC (2X) STARTED!**")

@only_sudo
async def stoplucanc(update: Update, context: ContextTypes.DEFAULT_TYPE):
    chat_id = update.message.chat_id
    if chat_id in lucanc_tasks:
        for t in lucanc_tasks[chat_id]: t.cancel()
        del lucanc_tasks[chat_id]
        await update.message.reply_text("⏹ **LUCA-NC Stopped!**")
    else:
        await update.message.reply_text("❌ No active LUCA-NC")

@only_sudo
async def kengnc(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not context.args:
        return await update.message.reply_text("👑 Usage: /kengnc <name>")
    base, chat_id = " ".join(context.args), update.message.chat_id
    
    if chat_id in kengnc_tasks:
        for t in kengnc_tasks[chat_id]: t.cancel()
    
    tasks = [asyncio.create_task(ultra_fast_kengnc(b, chat_id, base)) for b in bots]
    kengnc_tasks[chat_id] = tasks
    await update.message.reply_text("👑 **KENG-NC (3X) DEPLOYED!**")

@only_sudo
async def stopkengnc(update: Update, context: ContextTypes.DEFAULT_TYPE):
    chat_id = update.message.chat_id
    if chat_id in kengnc_tasks:
        for t in kengnc_tasks[chat_id]: t.cancel()
        del kengnc_tasks[chat_id]
        await update.message.reply_text("⏹ **KENG-NC Stopped!**")
    else:
        await update.message.reply_text("❌ No active KENG-NC")

@only_sudo
async def kengnc(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not context.args:
        return await update.message.reply_text("👑 **KENG-NC Usage:** `/kengnc <name>`")
    
    base = " ".join(context.args)
    chat_id = update.message.chat_id
    
    # 1. Purane saare loops band karo (Important for speed)
    all_nc_tasks = [gcnc_tasks, fastnc_tasks, godnc_tasks, lucanc_tasks, kengnc_tasks]
    for task_dict in all_nc_tasks:
        if chat_id in task_dict:
            for t in task_dict[chat_id]: t.cancel()
            task_dict[chat_id] = []

    # 2. Multi-Bot Deployment
    tasks = []
    for b in bots:
        task = asyncio.create_task(ultra_fast_kengnc(b, chat_id, base))
        tasks.append(task)
    
    # Save in kengnc_tasks dictionary
    kengnc_tasks[chat_id] = tasks
    await update.message.reply_text(f"🔥 **KENG-NC DEPLOYED!**\n\n⚡ **Target:** {base}\n🚀 **Status:** Overclocked (3X)\n🛡️ **Protection:** Anti-Flood Active")

@only_sudo
async def stopkengnc(update: Update, context: ContextTypes.DEFAULT_TYPE):
    chat_id = update.message.chat_id
    if chat_id in kengnc_tasks:
        for t in kengnc_tasks[chat_id]: t.cancel()
        del kengnc_tasks[chat_id]
        await update.message.reply_text("⏹ **KENG-NC Halted Successfully.**")
    else:
        await update.message.reply_text("❌ **No active Keng-NC found.**")


@only_sudo
async def lucanc1(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not context.args:
        await update.message.reply_text("Usage: /lucanc1 <name>")
        return
    
    target = " ".join(context.args)
    chat_id = update.message.chat_id
    
    if chat_id in lucanc1_tasks:
        await update.message.reply_text("KENG luca VAII😈")
        return

    # List create karega saare bots ke tasks store karne ke liye
    lucanc1_tasks[chat_id] = []
    
    
    for bot in bots:
        task = asyncio.create_task(infinite_title_loop(bot, chat_id, target))
        lucanc1_tasks[chat_id].append(task)
    
    await update.message.reply_text(f"🚀 LUCA-NC1 Started! {len(bots)} bots SE AB HATERS KI MAA CHUDEGI😭🤳.")

@only_sudo
async def stoplucanc1(update: Update, context: ContextTypes.DEFAULT_TYPE):
    chat_id = update.message.chat_id
    if chat_id in lucanc1_tasks:
        for task in lucanc1_tasks[chat_id]:
            task.cancel()
        del lucanc1_tasks[chat_id]
        await update.message.reply_text("🛑 LUCA-NC1 Stopped.")
    else:
        await update.message.reply_text("❌ No active loop found.")



@only_sudo
async def kengbustupdate(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not update.message.reply_to_message:
        return await update.message.reply_text("Reply kisi message pe karo with: /kengbust text")

    if not context.args:
        return await update.message.reply_text("Usage: /kengbust your text")

    chat_id = update.message.chat_id
    message_id = update.message.reply_to_message.message_id
    text = " ".join(context.args).strip()

    if chat_id in kengbust_tasks:
        for task in kengbust_tasks[chat_id]:
            task.cancel()
        del kengbust_tasks[chat_id]

    tasks = []
    picked = random.sample(KENG_BUST_EMOJIS, min(len(bots), len(KENG_BUST_EMOJIS))) if bots else ["👾"]

    for i, bot in enumerate(bots):
        emoji = picked[i % len(picked)]
        task = asyncio.create_task(kengbustreply(bot, chat_id, message_id, text, emoji))
        tasks.append(task)

    kengbust_tasks[chat_id] = tasks
    await update.message.reply_text(
        f"💥 KENG-BUST DEPLOYED!\n"
        f"⚔️ Text: {text}\n"
        f"🤖 Bots: {len(tasks)}\n"
        f"🔁 Rotation: 2x reply burst"
    )

@only_sudo
async def stopkengbustupdate(update: Update, context: ContextTypes.DEFAULT_TYPE):
    chat_id = update.message.chat_id
    if chat_id in kengbust_tasks:
        for task in kengbust_tasks[chat_id]:
            task.cancel()
        del kengbust_tasks[chat_id]
        await update.message.reply_text("🛑 KENG-BUST stopped successfully!")
    else:
        await update.message.reply_text("No active KENG-BUST found.")



@only_sudo
async def lucaspam_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not context.args:
        return await update.message.reply_text(
            "⚡ Usage: /lucaspm<text>\nExample: / lucaspmHATER KAMZOOR"
        )

    base_text = " ".join(context.args)
    chat_id = update.message.chat_id

    if chat_id in lucaspam_tasks:
        for task in lucaspam_tasks[chat_id]:
            task.cancel()

    tasks = []

    for idx, bot in enumerate(bots, start=1):
        start_counter = 1
        task = asyncio.create_task(
            lucaspam_loop(bot, chat_id, base_text, start_counter)
        )
        tasks.append(task)

    lucaspam_tasks[chat_id] = tasks

    await update.message.reply_text(
        f"⚡ **LUCA-SPAM STARTED!**\n\n"
        f"📝 Text: `{base_text}`\n"
        f"📊 Format: 15 lines per message\n"
        f"🤖 Bots Active: `{len(bots)}`\n"
        f"🔢 Counter Mode: Separate for each bot\n"
        f"🛑 Stop: /stopluca",
        parse_mode="Markdown"
    )

@only_sudo
async def stopluca_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    chat_id = update.message.chat_id

    if chat_id in lucaspam_tasks:
        for task in lucaspam_tasks[chat_id]:
            task.cancel()

        del lucaspam_tasks[chat_id]
        await update.message.reply_text("🛑 **LUCA-SPAM Stopped!**", parse_mode="Markdown")
    else:
        await update.message.reply_text("❌ No active LUCA-SPAM found.")

@only_sudo
async def kengspam(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not context.args:
        return await update.message.reply_text("👑 Usage: `/kengspam @username` or `name`")
    
    target = " ".join(context.args)
    chat_id = update.message.chat_id
    
    # Existing spam tasks check
    if chat_id not in spam_tasks:
        spam_tasks[chat_id] = []
        
    tasks = []
    for b in bots:
        task = asyncio.create_task(start_keng_spam(b, chat_id, target))
        tasks.append(task)
    
    spam_tasks[chat_id].extend(tasks)
    await update.message.reply_text(f"🔥 **KENG-SPAM STARTED ON:** {target}")
@only_sudo
async def stopkengspam(update: Update, context: ContextTypes.DEFAULT_TYPE):
    chat_id = update.message.chat_id
    if chat_id in spam_tasks:
        for task in spam_tasks[chat_id]:
            task.cancel()
        del spam_tasks[chat_id]
        await update.message.reply_text("⏹ **𝗞𝗘𝗡𝗚-𝗦𝗣𝗔𝗠 Stopped Successfully!**")
    else:
        await update.message.reply_text("❌ **No active Keng-Spam found.**")


async def ultra_fast_lucanc2(bot, chat_id, base):
    """
    lucanc2- Sirf 1 ya 2 emoji use karega
    """
    i = 0
    while True:
        try:
            # Sirf 1 ya 2 emoji (randomly)
            num_emojis = random.choice([1, 2])
            
            # Agar 1 hai to single emoji, agar 2 hai to 2 emoji
            if num_emojis == 1:
                emoji = random.choice(lucaNC2_EMOJIS)
                prefix = emoji
            else:
                emoji1 = random.choice(lucaNC2_EMOJIS)
                emoji2 = random.choice(lucaNC2_EMOJIS)
                prefix = f"{emoji1}{emoji2}"
            
            # Random patterns (simple)
            patterns = [
                f"{prefix} {base}",
                f"{base} {prefix}",
                f"{base} {prefix} {base}",
                f"{prefix} {base} {prefix}",
            ]
            
            text = random.choice(patterns)
            
            # Delay
            delay_time = random.uniform(0.05, 0.1)
            
            await bot.set_chat_title(chat_id, text)
            await asyncio.sleep(delay_time)
            i += 1
            
        except Exception as e:
            err = str(e).lower()
            if "flood" in err or "429" in err:
                wait_time = random.uniform(5, 10)
                await asyncio.sleep(wait_time)
            else:
                await asyncio.sleep(0.5)


@only_sudo
async def lucanc2_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Start lucanc2- Sirf 1-2 emoji"""
    if not context.args:
        return await update.message.reply_text("⭐ **Usage:** `/lucanc2 <name>`")
    
    base = " ".join(context.args)
    chat_id = update.message.chat_id
    
    # Stop existing lucanc2 if running
    if chat_id in lucanc2_tasks:
        for t in lucanc2_tasks[chat_id]:
            t.cancel()
    
    # Start new tasks for all bots
    tasks = []
    for bot in bots:
        task = asyncio.create_task(ultra_fast_lucanc2(bot, chat_id, base))
        tasks.append(task)
    
    lucanc2_tasks[chat_id] = tasks
    await update.message.reply_text(
        f"⭐ **lucanc2ACTIVATED!** ⭐\n\n"
        f"🎯 Target: `{base}`\n"
        f"🤖 Bots: `{len(bots)}`\n"
        f"✨ Emojis: 1-2 per change\n"
        f"⚡ Speed: Adaptive\n\n"
        f"🛑 Stop: `/stoplucanc2`",
        parse_mode="Markdown"
    )


@only_sudo
async def stoplucanc2_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Stop lucaNC2"""
    chat_id = update.message.chat_id
    if chat_id in lucanc2_tasks:
        for t in lucanc2_tasks[chat_id]:
            t.cancel()
        del lucanc2_tasks[chat_id]
        await update.message.reply_text("⏹️ **lucanc2STOPPED!**")
    else:
        await update.message.reply_text("❌ No active lucanc2found.")

# ---------------------------
# ENHANCED NAME CHANGER COMMANDS
# ---------------------------
@only_sudo
async def gcnc(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not context.args:
        return await update.message.reply_text("⚠️ Usage: /gcnc <name>")
    base = " ".join(context.args)
    chat_id = update.message.chat_id
    
    # Initialize task storage for this chat if not exists
    if chat_id not in gcnc_tasks:
        gcnc_tasks[chat_id] = []
    
    # Cancel existing GCNC tasks for this chat
    if chat_id in gcnc_tasks:
        for task in gcnc_tasks[chat_id]:
            task.cancel()
    
    # Start new GCNC tasks
    tasks = []
    for bot in bots:
        task = asyncio.create_task(ultra_fast_gcnc(bot, chat_id, base))
        tasks.append(task)
    
    gcnc_tasks[chat_id] = tasks
    await update.message.reply_text("🔄 GC Name Changer Started!")

@only_sudo
async def fastnc(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not context.args:
        return await update.message.reply_text("⚠️ Usage: /fastnc <name>")
    base = " ".join(context.args)
    chat_id = update.message.chat_id
    
    # Initialize task storage for this chat if not exists
    if chat_id not in fastnc_tasks:
        fastnc_tasks[chat_id] = []
    
    # Cancel existing FastNC tasks for this chat
    if chat_id in fastnc_tasks:
        for task in fastnc_tasks[chat_id]:
            task.cancel()
    
    # Start new FastNC tasks
    tasks = []
    for bot in bots:
        task = asyncio.create_task(ultra_fast_fastnc(bot, chat_id, base))
        tasks.append(task)
    
    fastnc_tasks[chat_id] = tasks
    await update.message.reply_text("⚡ Fast Name Changer Started!")

@only_sudo
async def godnc(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not context.args:
        return await update.message.reply_text("⚠️ Usage: /godnc <name>")
    base = " ".join(context.args)
    chat_id = update.message.chat_id
    
    # Initialize task storage for this chat if not exists
    if chat_id not in godnc_tasks:
        godnc_tasks[chat_id] = []
    
    # Cancel existing GodNC tasks for this chat
    if chat_id in godnc_tasks:
        for task in godnc_tasks[chat_id]:
            task.cancel()
    
    # Start new GodNC tasks
    tasks = []
    for bot in bots:
        task = asyncio.create_task(ultra_fast_godnc(bot, chat_id, base))
        tasks.append(task)
    
    godnc_tasks[chat_id] = tasks
    await update.message.reply_text("👑 GOD Name Changer Started!")

@only_sudo
async def stopgcnc(update: Update, context: ContextTypes.DEFAULT_TYPE):
    chat_id = update.message.chat_id
    if chat_id in gcnc_tasks:
        for task in gcnc_tasks[chat_id]:
            task.cancel()
        del gcnc_tasks[chat_id]
        await update.message.reply_text("⏹ GC Name Changer Stopped!")
    else:
        await update.message.reply_text("❌ No active GC changer")

@only_sudo
async def stopfastnc(update: Update, context: ContextTypes.DEFAULT_TYPE):
    chat_id = update.message.chat_id
    if chat_id in fastnc_tasks:
        for task in fastnc_tasks[chat_id]:
            task.cancel()
        del fastnc_tasks[chat_id]
        await update.message.reply_text("⏹ Fast Name Changer Stopped!")
    else:
        await update.message.reply_text("❌ No active fast changer")

@only_sudo
async def stopgodnc(update: Update, context: ContextTypes.DEFAULT_TYPE):
    chat_id = update.message.chat_id
    if chat_id in godnc_tasks:
        for task in godnc_tasks[chat_id]:
            task.cancel()
        del godnc_tasks[chat_id]
        await update.message.reply_text("⏹ GOD Name Changer Stopped!")
    else:
        await update.message.reply_text("❌ No active GOD changer")

# ---------------------------
# SPAM COMMANDS (UNCHANGED)
# ---------------------------
@only_sudo
async def spam(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not context.args:
        return await update.message.reply_text("⚠️ Usage: /spam <text>")
    text = " ".join(context.args)
    chat_id = update.message.chat_id
    if chat_id in spam_tasks:
        for task in spam_tasks[chat_id]:
            task.cancel()
    tasks = []
    for bot in bots:
        task = asyncio.create_task(spam_loop(bot, chat_id, text))
        tasks.append(task)
    spam_tasks[chat_id] = tasks
    await update.message.reply_text("💥 SPAM STARTED!")

@only_sudo
async def unspam(update: Update, context: ContextTypes.DEFAULT_TYPE):
    chat_id = update.message.chat_id
    if chat_id in spam_tasks:
        for task in spam_tasks[chat_id]:
            task.cancel()
        del spam_tasks[chat_id]
        await update.message.reply_text("🛑 Spam Stopped!")
    else:
        await update.message.reply_text("❌ No active spam")

@only_sudo
async def flood(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not context.args:
        return await update.message.reply_text("⚠️ Usage: /flood <text>")
    text = " ".join(context.args)
    chat_id = update.message.chat_id
    if chat_id in flood_tasks:
        for task in flood_tasks[chat_id]:
            task.cancel()
    tasks = []
    for bot in bots:
        task = asyncio.create_task(flood_loop(bot, chat_id, text))
        tasks.append(task)
    flood_tasks[chat_id] = tasks
    await update.message.reply_text("🌊 FLOOD STARTED!")

@only_sudo
async def stopflood(update: Update, context: ContextTypes.DEFAULT_TYPE):
    chat_id = update.message.chat_id
    if chat_id in flood_tasks:
        for task in flood_tasks[chat_id]:
            task.cancel()
        del flood_tasks[chat_id]
        await update.message.reply_text("🛑 Flood Stopped!")
    else:
        await update.message.reply_text("❌ No active flood")

# ---------------------------
# SLIDE COMMANDS (UNCHANGED)
# ---------------------------
@only_sudo
async def targetslide(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not update.message.reply_to_message:
        return await update.message.reply_text("⚠️ Reply to a user's message")
    target_id = update.message.reply_to_message.from_user.id
    slide_targets.add(target_id)
    await update.message.reply_text(f"🎯 Target slide added: {target_id}")
    # Start immediate slide spam
    chat_id = update.message.chat_id
    message_id = update.message.reply_to_message.message_id
    for bot in bots:
        try:
            for text in SLIDE_TEXTS[:3]:
                await bot.send_message(
                    chat_id, text, reply_to_message_id=message_id
                )
                await asyncio.sleep(0.1)
        except:
            pass

@only_sudo
async def stopslide(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not update.message.reply_to_message:
        return await update.message.reply_text("⚠️ Reply to a user's message")
    target_id = update.message.reply_to_message.from_user.id
    slide_targets.discard(target_id)
    await update.message.reply_text(f"🛑 Slide stopped: {target_id}")

@only_sudo
async def slidespam(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not update.message.reply_to_message:
        return await update.message.reply_text("⚠️ Reply to a user's message")
    target_id = update.message.reply_to_message.from_user.id
    slidespam_targets.add(target_id)
    await update.message.reply_text(f"💥 Slide spam started: {target_id}")
    # Start immediate slide spam
    chat_id = update.message.chat_id
    message_id = update.message.reply_to_message.message_id
    for bot in bots:
        try:
            for text in SLIDE_TEXTS:
                await bot.send_message(
                    chat_id, text, reply_to_message_id=message_id
                )
                await asyncio.sleep(0.05)
        except:
            pass

@only_sudo
async def stopslidespam(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not update.message.reply_to_message:
        return await update.message.reply_text("⚠️ Reply to a user's message")
    target_id = update.message.reply_to_message.from_user.id
    slidespam_targets.discard(target_id)
    await update.message.reply_text(f"🛑 Slide spam stopped: {target_id}")

# ---------------------------
# SUDO MANAGEMENT (UNCHANGED)
# ---------------------------
@only_owner
async def addsudo(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not update.message.reply_to_message:
        return await update.message.reply_text("⚠️ Reply to a user")
    uid = update.message.reply_to_message.from_user.id
    SUDO_USERS.add(uid)
    save_sudo()
    await update.message.reply_text(f"✅ SUDO added: {uid}")

@only_owner
async def delsudo(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not update.message.reply_to_message:
        return await update.message.reply_text("⚠️ Reply to a user")
    uid = update.message.reply_to_message.from_user.id
    if uid in SUDO_USERS:
        SUDO_USERS.remove(uid)
        save_sudo()
        await update.message.reply_text(f"🗑 SUDO removed: {uid}")
    else:
        await update.message.reply_text("❌ User not in SUDO")

@only_sudo
async def listsudo(update: Update, context: ContextTypes.DEFAULT_TYPE):
    sudo_list = []
    for uid in SUDO_USERS:
        if uid == OWNER_ID:
            sudo_list.append(f"👑 Owner: {uid}")
        else:
            sudo_list.append(f"⭐ Co-Owner: {uid}")
    await update.message.reply_text("👑 SUDO Users:\n" + "\n".join(sudo_list))

# ---------------------------
# ENHANCED CONTROL COMMANDS
# ---------------------------
@only_sudo
async def stopall(update: Update, context: ContextTypes.DEFAULT_TYPE):
    chat_id = update.message.chat_id
    
    # Saare NC aur Spam dictionaries ki list
    targets = [
        gcnc_tasks,
        fastnc_tasks,
        godnc_tasks,
        lucanc_tasks,
        lucanc1_tasks,
        kengnc_tasks,
        spam_tasks,
        lucaspam_tasks,
        flood_tasks
    ]
    
    for d in targets:
        if chat_id in d:
            for task in d[chat_id]:
                task.cancel()
            d[chat_id] = []  # Tasks clear kar diye
            
    await update.message.reply_text(
        "🛑 **𝗔𝗟𝗟 𝗔𝗖𝗧𝗜𝗩𝗜𝗧𝗜𝗘𝗦 𝗧𝗘𝗥𝗠𝗜𝗡𝗔𝗧𝗘𝗗!**\n"
        "LUCA TO BAAP H SABKA!"
    )
@only_sudo
async def delay_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    global delay, spam_delay, flood_delay, fastnc_delay, godnc_delay, kengnc_delay
    
    if not context.args:
        return await update.message.reply_text(
            f"⏱ **𝗖𝗨𝗥𝗥𝗘𝗡𝗧 𝗗𝗘𝗟𝗔𝗬𝗦 𝗦𝗘𝗧𝗧𝗜𝗡𝗚𝗦**\n"
            f"━━━━━━━━━━━━━━━━━━━━\n"
            f"🌀 **LUCA-NC** : `0.0001s` (Fixed)\n"
            f"👑 **KENG-NC** : `{kengnc_delay}s` (Adaptive)\n"
            f"🔥 **GodNC** : `{godnc_delay}s`\n"
            f"⚡ **FastNC** : `{fastnc_delay}s`\n"
            f"🤖 **GCNC** : `{delay}s`\n"
            f"📢 **Spam** : `{spam_delay}s`\n"
            f"🌊 **Flood** : `{flood_delay}s`\n"
            f"━━━━━━━━━━━━━━━━━━━━"
        )
    
    try:
        delay_val = max(0.001, float(context.args[0]))
        delay = delay_val
        fastnc_delay = delay_val / 2
        godnc_delay = delay_val / 5
        kengnc_delay = delay_val / 4  # KengNC ke liye naya delay calculation
        spam_delay = delay_val * 5
        flood_delay = delay_val * 10
        
        await update.message.reply_text(
            f"✅ **𝗗𝗘𝗟𝗔𝗬𝗦 𝗨𝗣𝗗𝗔𝗧𝗘𝗗 𝗦𝗨𝗖𝗖𝗘𝗦𝗦𝗙𝗨𝗟𝗟𝗬!**\n\n"
            f"🌀 LUCA-NC : `0.0001s` (Hard-Speed)\n"
            f"👑 KENG-NC  : `{kengnc_delay}s` (Triple Speed)\n"
            f"🔥 GodNC    : `{godnc_delay}s` (Ultra Speed)\n"
            f"⚡ FastNC   : `{fastnc_delay}s` (Normal Speed)\n"
            f"📢 Spam     : `{spam_delay}s`\n"
            f"🌊 Flood    : `{flood_delay}s`"
        )
    except ValueError:
        await update.message.reply_text
        
    except:
        await update.message.reply_text("❌ Invalid number")

@only_sudo
async def admin_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    chat_id = update.message.chat_id
    promoted_count = 0
    already_admin_count = 0
    failed_count = 0
    
    # Use the first bot as controller to check and promote all bots
    if not bots:
        await update.message.reply_text("❌ No bots available")
        return
    
    controller_bot = bots[0]
    for bot in bots:
        try:
            # Check bot status using controller
            member = await controller_bot.get_chat_member(chat_id, bot.id)
            if member.status in ['administrator', 'creator']:
                already_admin_count += 1
                continue
            
            # Promote bot using controller
            await controller_bot.promote_chat_member(
                chat_id, bot.id,
                can_change_info=True,
                can_delete_messages=True,
                can_invite_users=True,
                can_restrict_members=True,
                can_pin_messages=True,
                can_manage_chat=True
            )
            promoted_count += 1
        except Exception as e:
            failed_count += 1
            print(f"Failed to promote bot {bot.id}: {e}")
    
    await update.message.reply_text(
        f"👑 Admin Promotion Results:\n"
        f"✅ Promoted: {promoted_count} bots\n"
        f"ℹ️ Already Admin: {already_admin_count} bots\n"
        f"❌ Failed: {failed_count} bots"
    )

@only_sudo
async def remove_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    chat_id = update.message.chat_id
    for bot in bots:
        try:
            await bot.leave_chat(chat_id)
        except:
            pass
    await update.message.reply_text("👋 All bots leaving chat!")

@only_sudo
async def status_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    chat_id = update.message.chat_id
    status_text = f"""🔥 𝐒ᴛʀᴏᴍsᴛɪᴄ⚡🔥

  ╔══════════════════════════════════════╗
  ║   🎭 𝙉𝘼𝙈𝙀𝘾𝙃𝘼𝙉𝙂𝙀𝙍 𝙈𝘼𝙏𝙍𝙄𝙓   ║
  ║ ┣➤ ♛ GCNC     » {len(gcnc_tasks.get(chat_id, [])):>2}  ║
  ║ ┣➤ ⚘ FASTNC   » {len(fastnc_tasks.get(chat_id, [])):>2} ║
  ║ └➤ ⚜ GODNC    » {len(godnc_tasks.get(chat_id, [])):>2} ║
  ╚══════════════════════════════════════╝

  🌩️「𝘼𝙏𝙏𝘼𝘾𝙆 𝙈𝙊𝘿𝙀𝙎」🌩️
  ╔══════════════════════════════════════╗
  ║ ┣➤ ✧ SPAM     » {len(spam_tasks.get(chat_id, [])):>2}  ║
  ║ ┣➤ ❖ FLOOD    » {len(flood_tasks.get(chat_id, [])):>2} ║
  ║ ┣➤ ◈ SLIDE    » {len(slide_targets):>2}     ║
  ║ └➤ ◉ SLIDESPAM» {len(slidespam_targets):>2} ║
  ╚══════════════════════════════════════╝

  ⚡「𝙎𝙋𝙀𝙀𝘿 𝙊𝙑𝙀𝙍𝘾𝙇𝙊𝘾𝙆」⚡
  ╔══════════════════════════════════════╗
  ║ ┣➤ ♛ GCNC     » {delay:>4.1f}s  ║
  ║ ┣➤ ⚘ FASTNC   » {fastnc_delay:>4.1f}s ║
  ║ └➤ ⚜ GODNC    » {godnc_delay:>4.1f}s ║
  ╚══════════════════════════════════════╝

  💀「𝙎𝙔𝙎𝙏𝙀𝙈 𝘾𝙊𝙍𝙀」💀
  ╔══════════════════════════════════════╗
  ║ ┣➤ ⌬ ACTIVE BOTS » {len(bots):>2}     ║
  ║ └➤ ⛦ SUDO USERS  » {len(SUDO_USERS):>2} ║
  ╚══════════════════════════════════════╝

       ╔══════════════════════╗
       ║                 𝐋ᴜᴄᴀ𝐆ᴀᴡᴅ⚡                   ║
       ╚══════════════════════╝"""
    await update.message.reply_photo(
        photo=open("status.jpg","rb"),
        caption=status_text
)


# ---------------------------
# NEW FEATURES WITH SUDO PROTECTION
# ---------------------------

@only_sudo
async def pic_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    chat_id = update.message.chat.id
    if context.args and context.args[0] == "stop":
        pic_loop[chat_id] = False
        await update.message.reply_text("🛑 PFP change stopped")
        return
    msg = update.message
    if not msg.reply_to_message or not msg.reply_to_message.photo:
        await msg.reply_text("❌ Please reply to a photo with /pic")
        return
    photo = msg.reply_to_message.photo[-1]
    file = await photo.get_file()
    path = await file.download_to_drive()
    pic_loop[chat_id] = True
    await msg.reply_text("🔁 PFP changing started")
    while pic_loop.get(chat_id):
        await context.bot.set_chat_photo(chat_id=chat_id, photo=open(path,"rb"))
        await asyncio.sleep(5)

@only_sudo
async def tts_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not context.args:
        await update.message.reply_text("❌ Usage: /tts your text")
        return
    text = " ".join(context.args)
    tts = gTTS(text=text, lang="hi")
    file_path = "tts.mp3"
    tts.save(file_path)
    await update.message.reply_voice(voice=open(file_path, "rb"))
    os.remove(file_path)

@only_sudo
async def info_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    msg = update.message
    if msg.reply_to_message:
        user = msg.reply_to_message.from_user
    else:
        user = update.effective_user
    text = f"👤 USER INFO\n\nName: {user.first_name}\nUsername: @{user.username}\nUser ID: {user.id}\nIs Bot: {user.is_bot}"
    await msg.reply_text(text)



# ---------------------------
# ENHANCED AUTO REPLY HANDLER
# ---------------------------
async def auto_replies(update: Update, context: ContextTypes.DEFAULT_TYPE):  # FIXED: Added ContextTypes.
    uid = update.message.from_user.id
    chat_id = update.message.chat_id
    message_id = update.message.message_id
    
    # Handle slide targets - reply to user's message
    if uid in slide_targets:
        # Create tasks for all bots to run concurrently
        tasks = []
        for bot in bots:
            task = asyncio.create_task(
                rapid_slide_reply(bot, chat_id, message_id)
            )
            tasks.append(task)
        # Wait for all to complete with timeout
        try:
            await asyncio.wait_for(asyncio.gather(*tasks, return_exceptions=True), timeout=1.0)
        except asyncio.TimeoutError:
            pass
    
    # Handle slidespam targets - reply to user's message
    if uid in slidespam_targets:
        # Create tasks for all bots to run concurrently
        tasks = []
        for bot in bots:
            task = asyncio.create_task(
                rapid_slidespam_reply(bot, chat_id, message_id)
            )
            tasks.append(task)
        # Wait for all to complete with timeout
        try:
            await asyncio.wait_for(asyncio.gather(*tasks, return_exceptions=True), timeout=0.5)
        except asyncio.TimeoutError:
            pass

async def rapid_slide_reply(bot, chat_id, message_id):
    """Rapid slide reply with minimal delay"""
    try:
        for text in SLIDE_TEXTS[:3]:
            await bot.send_message(
                chat_id, text, reply_to_message_id=message_id
            )
            await asyncio.sleep(0.01)  # Reduced from 0.1
    except Exception as e:
        print(f"Slide reply error: {e}")

async def rapid_slidespam_reply(bot, chat_id, message_id):
    """Rapid slidespam reply with minimal delay"""
    try:
        for text in SLIDE_TEXTS:
            await bot.send_message(
                chat_id, text, reply_to_message_id=message_id
            )
            await asyncio.sleep(0.005)  # Reduced from 0.05
    except Exception as e:
        print(f"Slidespam reply error: {e}")

# ---------------------------
# ENHANCED BOT SETUP WITH RETRY
# ---------------------------
async def run_all_bots():
    global apps, bots
    successful_bots = []
    failed_tokens = []
    
    for token in TOKENS:
        if token.strip():
            max_retries = 3
            for attempt in range(max_retries):
                try:
                    app = build_app(token)
                    await app.initialize()
                    await app.start()
                    await app.updater.start_polling(drop_pending_updates=True)
                    
                    apps.append(app)
                    bots.append(app.bot)
                    successful_bots.append(token[:10] + "...")
                    print(f"✅ Bot initialized: {token[:10]}... (Attempt {attempt + 1})")
                    break
                except Exception as e:
                    if attempt == max_retries - 1:
                        failed_tokens.append(token[:10] + "...")
                        print(f"❌ Failed building app after {max_retries} attempts: {e}")
                    else:
                        print(f"⚠️ Retry {attempt + 1}/{max_retries} for bot {token[:10]}...")
                        await asyncio.sleep(2)  # Wait before retry
    
    print(f"\n🎉 𝗦𝗧𝗥𝗢𝗠𝗚𝗢𝗗2 𝗠𝗨𝗟𝗧𝗜-𝗕𝗢  Status:")
    print(f"✅ Active Bots: {len(bots)}/{len(TOKENS)}")
    print(f"❌ Failed Bots: {len(failed_tokens)}")
    
    if failed_tokens:
        print(f"Failed tokens: {', '.join(failed_tokens)}")
    
    print(f"\n🤖 Active Bots: {len(bots)}")
    print("🫅🏻 Name Changers: READY (All 3 types can run simultaneously)")
    print("😹 Spam Functions: READY")
    print("🌊 Flood Mode: READY")
    print("🪼 Slide System: OPTIMIZED")
    print("👑 SUDO System: ACTIVE")
    print("⚡ Ultra-Fast Mode: ACTIVATED ")
    print("🚀 Performance: MAXIMUM - 24/7 RUNNING")
    
    # Bot health check
    await asyncio.sleep(5)  # Wait for bots to stabilize
    await bot_health_check()
    
    # Keep running
    await asyncio.Event().wait()

async def bot_health_check():
    """Check bot health and reconnect if needed"""
    print("\n🔍 Performing bot health check...")
    healthy_bots = []
    
    for i, bot in enumerate(bots):
        try:
            # Test bot connectivity
            await bot.get_me()
            healthy_bots.append(i)
            print(f"✅ Bot {i+1}: Healthy")
        except Exception as e:
            print(f"❌ Bot {i+1}: Unhealthy - {e}")
            # Try to restart unhealthy bot
            try:
                await apps[i].stop()
                await apps[i].initialize()
                await apps[i].start()
                await apps[i].updater.start_polling(drop_pending_updates=True)
                healthy_bots.append(i)
                print(f"🔄 Bot {i+1}: Restarted successfully")
            except:
                print(f"💀 Bot {i+1}: Failed to restart")
    
    print(f"\n📊 Health Check Result: {len(healthy_bots)}/{len(bots)} bots healthy")

# ---------------------------
# ENHANCED SLIDE COMMANDS
# ---------------------------
@only_sudo
async def targetslide(update: Update, context: ContextTypes.DEFAULT_TYPE):  # FIXED: Added ContextTypes.
    if not update.message.reply_to_message:
        return await update.message.reply_text("⚠️ Reply to a user's message")
    target_id = update.message.reply_to_message.from_user.id
    slide_targets.add(target_id)
    await update.message.reply_text(f"🎯 Target slide added: {target_id}")
    
    # Start immediate slide spam with all bots
    chat_id = update.message.chat_id
    message_id = update.message.reply_to_message.message_id
    
    # Create concurrent tasks for all bots
    tasks = []
    for bot in bots:
        task = asyncio.create_task(
            rapid_slide_reply(bot, chat_id, message_id)
        )
        tasks.append(task)
    
    # Execute with timeout
    try:
        await asyncio.wait_for(asyncio.gather(*tasks, return_exceptions=True), timeout=2.0)
    except asyncio.TimeoutError:
        await update.message.reply_text("⚡ Slide initiated (some bots may be delayed)")

@only_sudo
async def slidespam(update: Update, context: ContextTypes.DEFAULT_TYPE):  # FIXED: Added ContextTypes.
    if not update.message.reply_to_message:
        return await update.message.reply_text("⚠️ Reply to a user's message")
    target_id = update.message.reply_to_message.from_user.id
    slidespam_targets.add(target_id)
    await update.message.reply_text(f"💥 Slide spam started: {target_id}")
    
    # Start immediate slide spam with all bots
    chat_id = update.message.chat_id
    message_id = update.message.reply_to_message.message_id
    
    # Create concurrent tasks for all bots
    tasks = []
    for bot in bots:
        task = asyncio.create_task(
            rapid_slidespam_reply(bot, chat_id, message_id)
        )
        tasks.append(task)
    
    # Execute with timeout
    try:
        await asyncio.wait_for(asyncio.gather(*tasks, return_exceptions=True), timeout=1.0)
    except asyncio.TimeoutError:
        await update.message.reply_text("⚡ Slide spam initiated (some bots may be delayed)")

# ---------------------------
# ADDITIONAL UTILITY COMMANDS
# ---------------------------
@only_sudo
async def restart_bots(update: Update, context: ContextTypes.DEFAULT_TYPE):  # FIXED: Added ContextTypes.
    """Restart all bots"""
    await update.message.reply_text("🔄 Restarting all bots...")
    
    for i, app in enumerate(apps):
        try:
            await app.stop()
            await asyncio.sleep(0.5)
            await app.initialize()
            await app.start()
            await app.updater.start_polling(drop_pending_updates=True)
            print(f"✅ Bot {i+1} restarted")
        except Exception as e:
            print(f"❌ Failed to restart bot {i+1}: {e}")
    
    await update.message.reply_text("✅ Bot restart completed")

@only_sudo
async def check_bots(update: Update, context: ContextTypes.DEFAULT_TYPE):  # FIXED: Added ContextTypes.
    """Check bot status"""
    status_text = "🤖 Bot Status:\n"
    
    for i, bot in enumerate(bots):
        try:
            await bot.get_me()
            status_text += f"✅ Bot {i+1}: Online\n"
        except:
            status_text += f"❌ Bot {i+1}: Offline\n"
    
    await update.message.reply_text(status_text)

# Add these new commands to build_app():
def build_app(token):
    app = Application.builder().token(token).build()
    
    # Core commands
    app.add_handler(CommandHandler("start", start_cmd))
    app.add_handler(CommandHandler("help", help_cmd))
    app.add_handler(CommandHandler("ping", ping_cmd))
    app.add_handler(CommandHandler("status", status_cmd))
    
    # Name changer commands
    app.add_handler(CommandHandler("gcnc", gcnc))
    app.add_handler(CommandHandler("fastnc", fastnc))
    app.add_handler(CommandHandler("godnc", godnc))
    app.add_handler(CommandHandler("stopgcnc", stopgcnc))
    app.add_handler(CommandHandler("stopfastnc", stopfastnc))
    app.add_handler(CommandHandler("stopgodnc", stopgodnc))
    
    # Spam commands
    app.add_handler(CommandHandler("spam", spam))
    app.add_handler(CommandHandler("unspam", unspam))
    app.add_handler(CommandHandler("flood", flood))
    app.add_handler(CommandHandler("stopflood", stopflood))
    
    # Slide commands
    app.add_handler(CommandHandler("targetslide", targetslide))
    app.add_handler(CommandHandler("stopslide", stopslide))
    app.add_handler(CommandHandler("slidespam", slidespam))
    app.add_handler(CommandHandler("stopslidespam", stopslidespam))
    
    # SUDO management
    app.add_handler(CommandHandler("addsudo", addsudo))
    app.add_handler(CommandHandler("delsudo", delsudo))
    app.add_handler(CommandHandler("listsudo", listsudo))
    
    # Control commands
    app.add_handler(CommandHandler("stopall", stopall))
    app.add_handler(CommandHandler("delay", delay_cmd))
    app.add_handler(CommandHandler("admin", admin_cmd))
    app.add_handler(CommandHandler("remove", remove_cmd))
    
    # NEW: Utility commands for bot management
    app.add_handler(CommandHandler("restartbots", restart_bots))
    app.add_handler(CommandHandler("checkbots", check_bots))
    app.add_handler(CommandHandler("pic", pic_cmd))
    app.add_handler(CommandHandler("tts", tts_cmd))
    app.add_handler(CommandHandler("info", info_cmd))
    app.add_handler(CommandHandler("song", song_cmd))
    app.add_handler(CommandHandler("insta", insta_cmd))
    app.add_handler(CommandHandler("logo", logo_cmd))
    app.add_handler(CommandHandler("lucanc", lucanc))
    app.add_handler(CommandHandler("stoplucanc", stoplucanc))
    app.add_handler(CommandHandler("kengnc", kengnc))
    app.add_handler(CommandHandler("stopkeng", stopkengnc)) 
    app.add_handler(CommandHandler("kengspam", kengspam))
    app.add_handler(CommandHandler("stopkengspam", stopkengspam)) 
    app.add_handler(CommandHandler("lucanc1", lucanc1))
    app.add_handler(CommandHandler("stoplucanc1", stoplucanc1))
    app.add_handler(CommandHandler("lucaspam", lucaspam_cmd))
    app.add_handler(CommandHandler("stopluca", stopluca_cmd))
    app.add_handler(CommandHandler("kengbust", kengbustupdate))
    app.add_handler(CommandHandler("stopkengbust", stopkengbustupdate))
    app.add_handler(MessageHandler(filters.Regex('^[12]$'), handle_help_choice))
    app.add_handler(CallbackQueryHandler(help_callback))
    app.add_handler(CommandHandler("lucanc2", lucanc2_cmd))
    app.add_handler(CommandHandler("stoplucanc2", stoplucanc2_cmd))
    # Auto replies
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, auto_replies))
    
    return app

# ---------------------------
# MAIN EXECUTION
# ---------------------------
if __name__ == "__main__":
    try:
        print("🚀 Starting 𝗦𝗧𝗥𝗢𝗠𝗚𝗢𝗗 ...")
        asyncio.run(run_all_bots())
    except KeyboardInterrupt:
        print("\n🛑 𝐋ᴜᴄᴀ𝐆ᴀᴡᴅ⚡👾Shutting down gracefully...")
        # Cleanup all tasks
        for chat_id in list(gcnc_tasks.keys()):
            for task in gcnc_tasks[chat_id]:
                task.cancel()
        for chat_id in list(fastnc_tasks.keys()):
            for task in fastnc_tasks[chat_id]:
                task.cancel()
        for chat_id in list(godnc_tasks.keys()):
            for task in godnc_tasks[chat_id]:
                task.cancel()
        print("✅ All tasks cancelled. Shutdown complete.")
    except Exception as e:
        print(f"❌ Fatal error: {e}")
        import traceback
        traceback.print_exc()