# 𝐺ꪮ꠹ꪮ 𝐁ᴏᴛ 
# 𝐅ɪx 𝐃ᴇʟᴀʏ 𝐀ᴄᴄᴏʀᴅɪɴɢ 𝐓ᴏ 𝐘ᴏᴜ 
import asyncio
import random
import threading
import time
from telegram import Update
from telegram.ext import Application, ContextTypes, MessageHandler, filters
import logging

logging.basicConfig(level=logging.WARNING)
logger = logging.getLogger(__name__)

# ============================================================
# CONFIGURATION
# ============================================================
OWNER_ID = 7069720635

BOT_TOKENS = [
    "8535078549:AAFaHf4U_MPW6Ux_PUW6VhvtQ3JURz3rED4",
    "8681101100:AAGRew9dRLUS7HD86t2HsyCZwJrXx9TJZ5Y",
   "8692349403:AAFBJFdZweXqpkiDLBoq8Xe4yE7n_OQ4nQM",
    "8603362680:AAFtzogk9HwAhZDupsP65o1TdTjwV4XYOJ8",
    "8319728619:AAGvwNVTH-tNBghA340qeCSPBnDgckwJrJY",
    "8549265202:AAF2R2lulFfQh4pFMKyq68GUFtLKxdhFnig",
    "8608360078:AAFqWvALQnMuQSkVe-e19TWZ1HeEgXF1yPE",
    "8130315271:AAGmG99lW7qxD24JrqCat3l00MA3R6H0xkw",
    "8682666099:AAGOZlxIKJipLD3SJ_PiYiZ_gZwrysZTCsw",
    "8393004600:AAGAZJqMGm8HPUTgXOltd0Nsw9wG6SyD_nY",
    "8651558939:AAEVpNePO34ghMbJnq6iqrtyR47-MDI7d1g",
    "8362915044:AAFoXqkmLzSkkeTBFbBwOHdDg5xSB4Z88PI",
   "8676621716:AAF7z6TrKNjA9mhzITkmthu2mgzmCBHAzi8",
    "8774709787:AAHFepQSYP9o3MA3pF7UKAgk86joXDVgfzg",
    "8288183398:AAGx-HqwnVWJ7dogerUw-N9DjsdOkBQIsWw",
    "8531122571:AAHIsFkkiCIHR4oyVb3kkd5Ke3Z6VuF_-ik",
    "8651606634:AAET3xjDfvByX5yQtubTNJlw8XIroKGok5w",
    "8309703684:AAEjOzZ6HFPOu5omTJBoTGu3ZBl5nkL4euQ",
    "8672143246:AAG-ZEEx6hl09u95n-WA6_JW7WYbGd6q23k",
    "8614074215:AAEZ7YAT0SuuTZXRZjljuLyR50EuYuWSCBM",
    
]

# ============================================================
# EMOJIS
# ============================================================
COUNTRY_EMOJIS = [
    "𝙏𝙈𝙆𝘾𒐫𒈙𒐫💚𒈙𒐫𒈙💚𒐫𒈙𒐫💚𒈙𒐫𒈙💚𒐫𒈙𒐫💚𒐫𒈙𒐫💚𒈙𒐫𒈙💚𒐫𒈙𒐫💚𒐫𒈙𒐫💚𒈙𒐫𒈙💚𒐫𒈙𒐫💚𒈙𒐫𒈙💚𒐫𒈙𒐫💚𒐫𒈙𒐫💚𒈙𒐫𒈙💚𒐫𒈙𒐫💚𒐫𒈙𒐫💚𒈙𒐫𒈙💚𒐫𒈙𒐫💚𒈙𒐫𒈙💚𒐫𒈙𒐫💚𒐫𒈙𒐫💚𒈙𒐫𒈙💚𒐫𒈙𒐫💚𒐫𒈙𒐫💚𒈙𒐫𒈙💚𒐫𒈙𒐫💚𒈙𒐫𒈙💚𒐫𒈙𒐫💚𒐫𒈙𒐫💚𒈙𒐫𒈙💚𒐫𒈙𒐫💚𒐫𒈙𒐫💚𒈙𒐫𒈙💚𒐫𒈙𒐫💚𒈙𒐫𒈙💚𒐫𒈙𒐫💚𒐫𒈙𒐫💚𒈙𒐫𒈙💚𒐫𒈙𒐫💚",
"𝓽ꪑ𝘬ᥴ 𒐫𒈙𒐫🤍𒈙𒐫𒈙🤍𒐫𒈙𒐫🤍𒈙𒐫𒈙🤍𒐫𒈙𒐫🤍𒐫𒈙𒐫🤍𒈙𒐫𒈙🤍𒐫𒈙𒐫🤍𒐫𒈙𒐫🤍𒈙𒐫𒈙🤍𒐫𒈙𒐫🤍𒈙𒐫𒈙🤍𒐫𒈙𒐫🤍𒐫𒈙𒐫🤍𒈙𒐫𒈙🤍𒐫𒈙𒐫🤍𒐫𒈙𒐫🤍𒈙𒐫𒈙🤍𒐫𒈙𒐫🤍𒈙𒐫𒈙🤍𒐫𒈙𒐫🤍𒐫𒈙𒐫🤍𒈙𒐫𒈙🤍𒐫𒈙𒐫🤍𒐫𒈙𒐫🤍𒈙𒐫𒈙🤍𒐫𒈙𒐫🤍𒈙𒐫𒈙🤍𒐫𒈙𒐫🤍𒐫𒈙𒐫🤍𒈙𒐫𒈙🤍𒐫𒈙𒐫🤍",
"𝓽ꪑ𝘬ᥴ 𒐫𒈙𒐫🩷𒈙𒐫𒈙🩷𒐫𒈙𒐫🩷𒈙𒐫𒈙🩷𒐫𒈙𒐫🩷𒐫𒈙𒐫🩷𒈙𒐫𒈙🩷𒐫𒈙𒐫🩷𒐫𒈙𒐫🩷𒈙𒐫𒈙🩷𒐫𒈙𒐫🩷𒈙𒐫𒈙🩷𒐫𒈙𒐫🩷𒐫𒈙𒐫🩷𒈙𒐫𒈙🩷𒐫𒈙𒐫🩷𒐫𒈙𒐫🩷𒈙𒐫𒈙🩷𒐫𒈙𒐫🩷𒈙𒐫𒈙🩷𒐫𒈙𒐫🩷𒐫𒈙𒐫🩷𒈙𒐫𒈙🩷𒐫𒈙𒐫🩷𒐫𒈙𒐫🩷𒈙𒐫𒈙🩷𒐫𒈙𒐫🩷𒈙𒐫𒈙🩷𒐫𒈙𒐫🩷𒐫𒈙𒐫🩷𒈙𒐫𒈙🩷𒐫𒈙𒐫🩷𒐫𒈙𒐫🩷𒈙𒐫𒈙🩷𒐫𒈙𒐫🩷𒈙𒐫𒈙🩷𒐫𒈙𒐫🩷",
]

FIRE_WATER_EMOJIS = [
    "Tᴇʀɪ ᴍꫝ 🐳🐳🐳🐳🐳🐳🐳🐳🐳🐳🐳🐳🐳🐳🐳🐳🐳🐳🐳🐳🐳🐳🐳🐳🐳🐳🐳🐳🐳🐳🐳🐳🐳🐳🐳🐳🐳🐳🐳🐳🐳🐳🐳🐳🐳🐳🐳🐳🐳🐳🐳 Wʜꫝʟᴇ ᴄʜᴏᴅᴇɢꫝ 👀",
    "Tᴇʀɪ ᴍꫝ 🐬🐬🐬🐬🐬🐬🐬🐬🐬🐬🐬🐬🐬🐬🐬🐬🐬🐬🐬🐬🐬🐬🐬🐬🐬🐬🐬🐬🐬🐬🐬🐬🐬🐬🐬🐬🐬🐬🐬🐬🐬🐬🐬🐬🐬🐬🐬🐬🐬🐬🐬 Dᴏʟᴘʜɪɴ ᴄʜᴏᴅᴇɢꫝ 👀",
    "Tᴇʀɪ ᴍꫝ 🦄🦄🦄🦄🦄🦄🦄🦄🦄🦄🦄🦄🦄🦄🦄🦄🦄🦄🦄🦄🦄🦄🦄🦄🦄🦄🦄🦄🦄🦄🦄🦄🦄🦄🦄🦄🦄🦄🦄🦄🦄🦄🦄🦄🦄🦄🦄🦄🦄🦄🦄 Uɴɪᴄᴏʀɴ ᴄʜᴏᴅᴇɢꫝ 👀",
    "Tᴇʀɪ ᴍꫝ 🦎🦎🦎🦎🦎🦎🦎🦎🦎🦎🦎🦎🦎🦎🦎🦎🦎🦎🦎🦎🦎🦎🦎🦎🦎🦎🦎🦎🦎🦎🦎🦎🦎🦎🦎🦎🦎🦎🦎🦎🦎🦎🦎🦎🦎🦎🦎🦎🦎🦎🦎 Lɪᴢꫝʀᴅ ᴄʜᴏᴅᴇɢꫝ 👀",
    "Tᴇʀɪ ᴍꫝ 🐉🐉🐉🐉🐉🐉🐉🐉🐉🐉🐉🐉🐉🐉🐉🐉🐉🐉🐉🐉🐉🐉🐉🐉🐉🐉🐉🐉🐉🐉🐉🐉🐉🐉🐉🐉🐉🐉🐉🐉🐉🐉🐉🐉🐉🐉🐉🐉🐉🐉🐉 Dʀꫝɢᴏɴ ᴄʜᴏᴅᴇɢꫝ 👀",
    "Tᴇʀɪ ᴍꫝ 🐼🐼🐼🐼🐼🐼🐼🐼🐼🐼🐼🐼🐼🐼🐼🐼🐼🐼🐼🐼🐼🐼🐼🐼🐼🐼🐼🐼🐼🐼🐼🐼🐼🐼🐼🐼🐼🐼🐼🐼🐼🐼🐼🐼🐼🐼🐼🐼🐼🐼🐼 Pꫝɴᴅꫝ ᴄʜᴏᴅᴇɢꫝ 👀",
    "Tᴇʀɪ ᴍꫝ 🐒🐒🐒🐒🐒🐒🐒🐒🐒🐒🐒🐒🐒🐒🐒🐒🐒🐒🐒🐒🐒🐒🐒🐒🐒🐒🐒🐒🐒🐒🐒🐒🐒🐒🐒🐒🐒🐒🐒🐒🐒🐒🐒🐒🐒🐒🐒🐒🐒🐒🐒 Mᴏɴᴋᴇʏ ᴄʜᴏᴅᴇɢꫝ 👀",
    "Tᴇʀɪ ᴍꫝ 🐍🐍🐍🐍🐍🐍🐍🐍🐍🐍🐍🐍🐍🐍🐍🐍🐍🐍🐍🐍🐍🐍🐍🐍🐍🐍🐍🐍🐍🐍🐍🐍🐍🐍🐍🐍🐍🐍🐍🐍🐍🐍🐍🐍🐍🐍🐍🐍🐍🐍🐍 Sɴꫝᴋᴇ ᴄʜᴏᴅᴇɢꫝ 👀",
    "Tᴇʀɪ ᴍꫝ 🐙🐙🐙🐙🐙🐙🐙🐙🐙🐙🐙🐙🐙🐙🐙🐙🐙🐙🐙🐙🐙🐙🐙🐙🐙🐙🐙🐙🐙🐙🐙🐙🐙🐙🐙🐙🐙🐙🐙🐙🐙🐙🐙🐙🐙🐙🐙🐙🐙🐙🐙 Oᴄᴛᴏᴘꪊs ᴄʜᴏᴅᴇɢꫝ 👀",
    "Tᴇʀɪ ᴍꫝ 🦩🦩🦩🦩🦩🦩🦩🦩🦩🦩🦩🦩🦩🦩🦩🦩🦩🦩🦩🦩🦩🦩🦩🦩🦩🦩🦩🦩🦩🦩🦩🦩🦩🦩🦩🦩🦩🦩🦩🦩🦩🦩🦩🦩🦩🦩🦩🦩🦩🦩🦩 Fʟꫝᴍɪɴɢᴏ ᴄʜᴏᴅᴇɢꫝ 👀",
    "Tᴇʀɪ ᴍꫝ 🦇🦇🦇🦇🦇🦇🦇🦇🦇🦇🦇🦇🦇🦇🦇🦇🦇🦇🦇🦇🦇🦇🦇🦇🦇🦇🦇🦇🦇🦇🦇🦇🦇🦇🦇🦇🦇🦇🦇🦇🦇🦇🦇🦇🦇🦇🦇🦇🦇🦇🦇 Bꫝᴛ ᴄʜᴏᴅᴇɢꫝ 👀",
    "Tᴇʀɪ ᴍꫝ 🦔🦔🦔🦔🦔🦔🦔🦔🦔🦔🦔🦔🦔🦔🦔🦔🦔🦔🦔🦔🦔🦔🦔🦔🦔🦔🦔🦔🦔🦔🦔🦔🦔🦔🦔🦔🦔🦔🦔🦔🦔🦔🦔🦔🦔🦔🦔🦔🦔🦔🦔 Pᴏʀᴄꪊᴘɪɴᴇ ᴄʜᴏᴅᴇɢꫝ 👀",
    "Tᴇʀɪ ᴍꫝ 🦜🦜🦜🦜🦜🦜🦜🦜🦜🦜🦜🦜🦜🦜🦜🦜🦜🦜🦜🦜🦜🦜🦜🦜🦜🦜🦜🦜🦜🦜🦜🦜🦜🦜🦜🦜🦜🦜🦜🦜🦜🦜🦜🦜🦜🦜🦜🦜🦜🦜🦜 Pꫝʀʀᴏᴛ ᴄʜᴏᴅᴇɢꫝ 👀",
    "Tᴇʀɪ ᴍꫝ 🪼🪼🪼🪼🪼🪼🪼🪼🪼🪼🪼🪼🪼🪼🪼🪼🪼🪼🪼🪼🪼🪼🪼🪼🪼🪼🪼🪼🪼🪼🪼🪼🪼🪼🪼🪼🪼🪼🪼🪼🪼🪼🪼🪼🪼🪼🪼🪼🪼🪼🪼 Jᴇʟʟʏғɪsʜ ᴄʜᴏᴅᴇɢꫝ 👀",
    "Tᴇʀɪ ᴍꫝ 🦁🦁🦁🦁🦁🦁🦁🦁🦁🦁🦁🦁🦁🦁🦁🦁🦁🦁🦁🦁🦁🦁🦁🦁🦁🦁🦁🦁🦁🦁🦁🦁🦁🦁🦁🦁🦁🦁🦁🦁🦁🦁🦁🦁🦁🦁🦁🦁🦁🦁🦁 Lɪᴏɴ ᴄʜᴏᴅᴇɢꫝ 👀",
    "Tᴇʀɪ ᴍꫝ 🐯🐯🐯🐯🐯🐯🐯🐯🐯🐯🐯🐯🐯🐯🐯🐯🐯🐯🐯🐯🐯🐯🐯🐯🐯🐯🐯🐯🐯🐯🐯🐯🐯🐯🐯🐯🐯🐯🐯🐯🐯🐯🐯🐯🐯🐯🐯🐯🐯🐯🐯 Tɪɢᴇʀ ᴄʜᴏᴅᴇɢꫝ 👀",
     "Tᴇʀɪ ᴍꫝ 🐳🐳🐳🐳🐳🐳🐳🐳🐳🐳🐳🐳🐳🐳🐳🐳🐳🐳🐳🐳🐳🐳🐳🐳🐳🐳🐳🐳🐳🐳🐳🐳🐳🐳🐳🐳🐳🐳🐳🐳🐳🐳🐳🐳🐳🐳🐳🐳🐳🐳🐳 Wʜꫝʟᴇ ᴄʜᴏᴅᴇɢꫝ 👀",
    "Tᴇʀɪ ᴍꫝ 🐬🐬🐬🐬🐬🐬🐬🐬🐬🐬🐬🐬🐬🐬🐬🐬🐬🐬🐬🐬🐬🐬🐬🐬🐬🐬🐬🐬🐬🐬🐬🐬🐬🐬🐬🐬🐬🐬🐬🐬🐬🐬🐬🐬🐬🐬🐬🐬🐬🐬🐬 Dᴏʟᴘʜɪɴ ᴄʜᴏᴅᴇɢꫝ 👀",
    "Tᴇʀɪ ᴍꫝ 🦄🦄🦄🦄🦄🦄🦄🦄🦄🦄🦄🦄🦄🦄🦄🦄🦄🦄🦄🦄🦄🦄🦄🦄🦄🦄🦄🦄🦄🦄🦄🦄🦄🦄🦄🦄🦄🦄🦄🦄🦄🦄🦄🦄🦄🦄🦄🦄🦄🦄🦄 Uɴɪᴄᴏʀɴ ᴄʜᴏᴅᴇɢꫝ 👀",
    "Tᴇʀɪ ᴍꫝ 🦎🦎🦎🦎🦎🦎🦎🦎🦎🦎🦎🦎🦎🦎🦎🦎🦎🦎🦎🦎🦎🦎🦎🦎🦎🦎🦎🦎🦎🦎🦎🦎🦎🦎🦎🦎🦎🦎🦎🦎🦎🦎🦎🦎🦎🦎🦎🦎🦎🦎🦎 Lɪᴢꫝʀᴅ ᴄʜᴏᴅᴇɢꫝ 👀",
    "Tᴇʀɪ ᴍꫝ 🐉🐉🐉🐉🐉🐉🐉🐉🐉🐉🐉🐉🐉🐉🐉🐉🐉🐉🐉🐉🐉🐉🐉🐉🐉🐉🐉🐉🐉🐉🐉🐉🐉🐉🐉🐉🐉🐉🐉🐉🐉🐉🐉🐉🐉🐉🐉🐉🐉🐉🐉 Dʀꫝɢᴏɴ ᴄʜᴏᴅᴇɢꫝ 👀",
    "Tᴇʀɪ ᴍꫝ 🐼🐼🐼🐼🐼🐼🐼🐼🐼🐼🐼🐼🐼🐼🐼🐼🐼🐼🐼🐼🐼🐼🐼🐼🐼🐼🐼🐼🐼🐼🐼🐼🐼🐼🐼🐼🐼🐼🐼🐼🐼🐼🐼🐼🐼🐼🐼🐼🐼🐼🐼 Pꫝɴᴅꫝ ᴄʜᴏᴅᴇɢꫝ 👀",
    "Tᴇʀɪ ᴍꫝ 🐒🐒🐒🐒🐒🐒🐒🐒🐒🐒🐒🐒🐒🐒🐒🐒🐒🐒🐒🐒🐒🐒🐒🐒🐒🐒🐒🐒🐒🐒🐒🐒🐒🐒🐒🐒🐒🐒🐒🐒🐒🐒🐒🐒🐒🐒🐒🐒🐒🐒🐒 Mᴏɴᴋᴇʏ ᴄʜᴏᴅᴇɢꫝ 👀",
    "Tᴇʀɪ ᴍꫝ 🐍🐍🐍🐍🐍🐍🐍🐍🐍🐍🐍🐍🐍🐍🐍🐍🐍🐍🐍🐍🐍🐍🐍🐍🐍🐍🐍🐍🐍🐍🐍🐍🐍🐍🐍🐍🐍🐍🐍🐍🐍🐍🐍🐍🐍🐍🐍🐍🐍🐍🐍 Sɴꫝᴋᴇ ᴄʜᴏᴅᴇɢꫝ 👀",
    "Tᴇʀɪ ᴍꫝ 🐙🐙🐙🐙🐙🐙🐙🐙🐙🐙🐙🐙🐙🐙🐙🐙🐙🐙🐙🐙🐙🐙🐙🐙🐙🐙🐙🐙🐙🐙🐙🐙🐙🐙🐙🐙🐙🐙🐙🐙🐙🐙🐙🐙🐙🐙🐙🐙🐙🐙🐙 Oᴄᴛᴏᴘꪊs ᴄʜᴏᴅᴇɢꫝ 👀",
    "Tᴇʀɪ ᴍꫝ 🦩🦩🦩🦩🦩🦩🦩🦩🦩🦩🦩🦩🦩🦩🦩🦩🦩🦩🦩🦩🦩🦩🦩🦩🦩🦩🦩🦩🦩🦩🦩🦩🦩🦩🦩🦩🦩🦩🦩🦩🦩🦩🦩🦩🦩🦩🦩🦩🦩🦩🦩 Fʟꫝᴍɪɴɢᴏ ᴄʜᴏᴅᴇɢꫝ 👀",
    "Tᴇʀɪ ᴍꫝ 🦇🦇🦇🦇🦇🦇🦇🦇🦇🦇🦇🦇🦇🦇🦇🦇🦇🦇🦇🦇🦇🦇🦇🦇🦇🦇🦇🦇🦇🦇🦇🦇🦇🦇🦇🦇🦇🦇🦇🦇🦇🦇🦇🦇🦇🦇🦇🦇🦇🦇🦇 Bꫝᴛ ᴄʜᴏᴅᴇɢꫝ 👀",
    "Tᴇʀɪ ᴍꫝ 🦔🦔🦔🦔🦔🦔🦔🦔🦔🦔🦔🦔🦔🦔🦔🦔🦔🦔🦔🦔🦔🦔🦔🦔🦔🦔🦔🦔🦔🦔🦔🦔🦔🦔🦔🦔🦔🦔🦔🦔🦔🦔🦔🦔🦔🦔🦔🦔🦔🦔🦔 Pᴏʀᴄꪊᴘɪɴᴇ ᴄʜᴏᴅᴇɢꫝ 👀",

"Tᴇʀɪ ᴍꫝ 🦜🦜🦜🦜🦜🦜🦜🦜🦜🦜🦜🦜🦜🦜🦜🦜🦜🦜🦜🦜🦜🦜🦜🦜🦜🦜🦜🦜🦜🦜🦜🦜🦜🦜🦜🦜🦜🦜🦜🦜🦜🦜🦜🦜🦜🦜🦜🦜🦜🦜🦜 Pꫝʀʀᴏᴛ ᴄʜᴏᴅᴇɢꫝ 👀",
    "Tᴇʀɪ ᴍꫝ 🪼🪼🪼🪼🪼🪼🪼🪼🪼🪼🪼🪼🪼🪼🪼🪼🪼🪼🪼🪼🪼🪼🪼🪼🪼🪼🪼🪼🪼🪼🪼🪼🪼🪼🪼🪼🪼🪼🪼🪼🪼🪼🪼🪼🪼🪼🪼🪼🪼🪼🪼 Jᴇʟʟʏғɪsʜ ᴄʜᴏᴅᴇɢꫝ 👀",
    "Tᴇʀɪ ᴍꫝ 🦁🦁🦁🦁🦁🦁🦁🦁🦁🦁🦁🦁🦁🦁🦁🦁🦁🦁🦁🦁🦁🦁🦁🦁🦁🦁🦁🦁🦁🦁🦁🦁🦁🦁🦁🦁🦁🦁🦁🦁🦁🦁🦁🦁🦁🦁🦁🦁🦁🦁🦁 Lɪᴏɴ ᴄʜᴏᴅᴇɢꫝ 👀",
    "Tᴇʀɪ ᴍꫝ 🐯🐯🐯🐯🐯🐯🐯🐯🐯🐯🐯🐯🐯🐯🐯🐯🐯🐯🐯🐯🐯🐯🐯🐯🐯🐯🐯🐯🐯🐯🐯🐯🐯🐯🐯🐯🐯🐯🐯🐯🐯🐯🐯🐯🐯🐯🐯🐯🐯🐯🐯 Tɪɢᴇʀ ᴄʜᴏᴅᴇɢꫝ 👀",
]

MOON_EMOJIS = ["🌑","🌒","🌓","🌔","🌕","🌖","🌗","🌘"]

HEART_EMOJIS = [
    "𝓽ꪑ𝘬ᥴ ‎ ‌‎🟨▓░▓░▓░▓░▓░▓░▓░▓░▓░▓░▓░▓░▓░▓░▓░▓🟨 𒈙⸻◼️𒈙⸻◼️𒈙⸻◼️𒈙⸻◼️𒈙⸻◼️𒈙⸻◼️𒈙⸻◼️𒈙⸻◼️𒈙⸻◼️𒈙⸻◼️𒈙⸻◼️𒈙⸻◼️𒈙⸻◼️𒈙⸻◼️𒈙⸻◼️𒈙⸻◼️𒈙⸻◼️𒈙⸻◼️𒈙⸻◼️𒈙⸻◼️𒈙⸻◼️𒈙⸻◼️𒈙⸻◼️🟨▓░▓░▓░▓░▓░▓░▓░▓░▓░▓░▓░▓░▓░▓░▓░▓🟨",
    " 𝓽ꪑ𝘬ᥴ ‌‎🟨▓░▓░▓░▓░▓░▓░▓░▓░▓░▓░▓░▓░▓░▓░▓░▓🟨 𒈙⸻🔲𒈙⸻🔲𒈙⸻🔲𒈙⸻🔲𒈙⸻🔲𒈙⸻🔲𒈙⸻🔲𒈙⸻🔲𒈙⸻🔲𒈙⸻🔲𒈙⸻🔲𒈙⸻🔲𒈙⸻🔲𒈙⸻🔲𒈙⸻🔲𒈙⸻🔲𒈙⸻🔲𒈙⸻🔲𒈙⸻🔲𒈙⸻🔲𒈙⸻🔲𒈙⸻🔲𒈙⸻🔲🟨▓░▓░▓░▓░▓░▓░▓░▓░▓░▓░▓░▓░▓░▓░▓░▓🟨",
    " 𝓽ꪑ𝘬ᥴ ‎ ‌‎🟨▓░▓░▓░▓░▓░▓░▓░▓░▓░▓░▓░▓░▓░▓░▓░▓🟨 𒈙⸻◻️𒈙⸻◻️𒈙⸻◻️𒈙⸻◻️𒈙⸻◻️𒈙⸻◻️𒈙⸻◻️𒈙⸻◻️𒈙⸻◻️𒈙⸻◻️𒈙⸻◻️𒈙⸻◻️𒈙⸻◻️𒈙⸻◻️𒈙⸻◻️𒈙⸻◻️𒈙⸻◻️𒈙⸻◻️𒈙⸻◻️𒈙⸻◻️𒈙⸻◻️𒈙⸻◻️𒈙⸻◻️🟨▓░▓░▓░▓░▓░▓░▓░▓░▓░▓░▓░▓░▓░▓░▓░▓🟨",
    " 𝓽ꪑ𝘬ᥴ ‎ ‌‎🟨▓░▓░▓░▓░▓░▓░▓░▓░▓░▓░▓░▓░▓░▓░▓░▓🟨 𒈙⸻🟥𒈙⸻🟥𒈙⸻🟥𒈙⸻🟥𒈙⸻🟥𒈙⸻🟥𒈙⸻🟥𒈙⸻🟥𒈙⸻🟥𒈙⸻🟥𒈙⸻🟥𒈙⸻🟥𒈙⸻🟥𒈙⸻🟥𒈙⸻🟥𒈙⸻🟥𒈙⸻🟥𒈙⸻🟥𒈙⸻🟥𒈙⸻🟥𒈙⸻🟥🟨▓░▓░▓░▓░▓░▓░▓░▓░▓░▓░▓░▓░▓░▓░▓░▓🟨",
    " 𝓽ꪑ𝘬ᥴ 🟨▓░▓░▓░▓░▓░▓░▓░▓░▓░▓░▓░▓░▓░▓░▓░▓🟨 𒈙⸻🟧𒈙⸻🟧𒈙⸻🟧𒈙⸻🟧𒈙⸻🟧𒈙⸻🟧𒈙⸻🟧𒈙⸻🟧𒈙⸻🟧𒈙⸻🟧𒈙⸻🟧𒈙⸻🟧𒈙⸻🟧𒈙⸻🟧𒈙⸻🟧𒈙⸻🟧𒈙⸻🟧𒈙⸻🟧𒈙⸻🟧𒈙⸻🟧𒈙⸻🟧🟨▓░▓░▓░▓░▓░▓░▓░▓░▓░▓░▓░▓░▓░▓░▓░▓🟨",
    " 𝓽ꪑ𝘬ᥴ 🟨▓░▓░▓░▓░▓░▓░▓░▓░▓░▓░▓░▓░▓░▓░▓░▓🟨 𒈙⸻🟩𒈙⸻🟩𒈙⸻🟩𒈙⸻🟩𒈙⸻🟩𒈙⸻🟩𒈙⸻🟩𒈙⸻🟩𒈙⸻🟩𒈙⸻🟩𒈙⸻🟩𒈙⸻🟩𒈙⸻🟩𒈙⸻🟩𒈙⸻🟩𒈙⸻🟩𒈙⸻🟩𒈙⸻🟩𒈙⸻🟩𒈙⸻🟩𒈙⸻🟩🟨▓░▓░▓░▓░▓░▓░▓░▓░▓░▓░▓░▓░▓░▓░▓░▓🟨",
    " 𝓽ꪑ𝘬ᥴ 🟨▓░▓░▓░▓░▓░▓░▓░▓░▓░▓░▓░▓░▓░▓░▓░▓🟨 𒈙⸻🟦𒈙⸻🟦𒈙⸻🟦𒈙⸻🟦𒈙⸻🟦𒈙⸻🟦𒈙⸻🟦𒈙⸻🟦𒈙⸻🟦𒈙⸻🟦𒈙⸻🟦𒈙⸻🟦𒈙⸻🟦𒈙⸻🟦𒈙⸻🟦𒈙⸻🟦𒈙⸻🟦𒈙⸻🟦𒈙⸻🟦𒈙⸻🟦𒈙⸻🟦🟨▓░▓░▓░▓░▓░▓░▓░▓░▓░▓░▓░▓░▓░▓░▓░▓🟨",
    " 𝓽ꪑ𝘬ᥴ ‌‎🟨▓░▓░▓░▓░▓░▓░▓░▓░▓░▓░▓░▓░▓░▓░▓░▓🟨 𒈙⸻🟪𒈙⸻🟪𒈙⸻🟪𒈙⸻🟪𒈙⸻🟪𒈙⸻🟪𒈙⸻🟪𒈙⸻🟪𒈙⸻🟪𒈙⸻🟪𒈙⸻🟪𒈙⸻🟪𒈙⸻🟪𒈙⸻🟪𒈙⸻🟪𒈙⸻🟪𒈙⸻🟪𒈙⸻🟪𒈙⸻🟪𒈙⸻🟪𒈙⸻🟪🟨▓░▓░▓░▓░▓░▓░▓░▓░▓░▓░▓░▓░▓░▓░▓░▓🟨",
    " 𝓽ꪑ𝘬ᥴ ‎ ‌‎🟨▓░▓░▓░▓░▓░▓░▓░▓░▓░▓░▓░▓░▓░▓░▓░▓🟨 𒈙⸻🟫𒈙⸻🟫𒈙⸻🟫𒈙⸻🟫𒈙⸻🟫𒈙⸻🟫𒈙⸻🟫𒈙⸻🟫𒈙⸻🟫𒈙⸻🟫𒈙⸻🟫𒈙⸻🟫𒈙⸻🟫𒈙⸻🟫𒈙⸻🟫𒈙⸻🟫𒈙⸻🟫𒈙⸻🟫𒈙⸻🟫𒈙⸻🟫𒈙⸻🟫🟨▓░▓░▓░▓░▓░▓░▓░▓░▓░▓░▓░▓░▓░▓░▓░▓🟨",
    "  ‎𝓽ꪑ𝘬ᥴ ‌‎🟨▓░▓░▓░▓░▓░▓░▓░▓░▓░▓░▓░▓░▓░▓░▓░▓🟨 𒈙⸻⬜𒈙⸻⬜𒈙⸻⬜𒈙⸻⬜𒈙⸻⬜𒈙⸻⬜𒈙⸻⬜𒈙⸻⬜𒈙⸻⬜𒈙⸻⬜𒈙⸻⬜𒈙⸻⬜𒈙⸻⬜𒈙⸻⬜𒈙⸻⬜𒈙⸻⬜𒈙⸻⬜𒈙⸻⬜𒈙⸻⬜𒈙⸻⬜𒈙⸻⬜𒈙⸻⬜🟨▓░▓░▓░▓░▓░▓░▓░▓░▓░▓░▓░▓░▓░▓░▓░▓🟨", 
]

# ============================================================
# TEXTS
# ============================================================
_SPAM_BASE = [
    "˖𖦹<target> ʙʜᴀɴɢɪ ᴋᴇ ʟᴀᴅᴋᴇ ᴀᴜᴋᴀᴛ ʙᴀɴᴀ ғʏᴛᴇʀ ʙᴀɴ ɴᴇ ᴋɪ {🤢} 𖦹⊹ ࣪ ˖𓆝 𓆟 𓆞⊹ ࣪ ˖𖦹\n"*10,
    "𝐀ɴ𝐓ᴀ𝐑 𝐌ᴀ𝐍ᴛ𝐀ʀ 𝐒ʜ𝐀ᴛ𝐀ɴ𝐈 𝐊ʜ𝐎ᴘ𝐃ᴀ انتر منتر شیطانی کھوپڑا <target> 𝐓ᴇ𝐑ɪ 𝐌ᴀ𝐀 𝐊ᴀ 𝐁ʜ𝐎s𝐃ᴀ  -/- ❤️‍🩹\n"*10,
    "𝐀ɴ𝐓ᴀ𝐑 𝐌ᴀ𝐍ᴛ𝐀ʀ 𝐒ʜ𝐀ᴛ𝐀ɴ𝐈 𝐊ʜ𝐎ᴘ𝐃ᴀ انتر منتر شیطانی کھوپڑا <target> 𝐓ᴇ𝐑ɪ 𝐌ᴀ𝐀 𝐊ᴀ 𝐁ʜ𝐎s𝐃ᴀ  -/- 🤍\n"*10,
    "<target> sꪶꪖꪜꫀ ִֶָ. ..𓂃 ࣪ ִֶָ🌈་༘࿐  𝗟𝗡𝗗 𝗖𝗛𝗢𝗢𝗦 -/- 🥵\n"*10,
    "<target> ᴛᴇʀɪ ᴍᴀᴀ ᴋᴏ ɪᴛɴᴀ ᴄʜᴏᴅᴜɴɢᴀ ᴋɪ ɴᴇxᴛ ᴛɪᴍᴇ ᴄʜᴜᴅɴᴇ ʟᴀʏᴀᴋ ɴʜɪ ʀᴀʜᴇɢɪ  {😂] ﹌﹌﹌﹌﹌﹌﹌﹌﹌﹌﹌﹌﹌﹌﹌﹌﹌﹌﹌\n"*10,
]
SPAM_TEXTS = _SPAM_BASE * 10  # 50 total

SLIDE_TEXTS = [
    "Cp cp mein maja ny bolke app अपनी मां कितने अच्छे से चूदwate हो😎🔥😎🔥😎",
    "तेरी मां को इतना चोदा है मैने \nअपनी मां से पूछ आज भी याद करती होगी मुझे 🙈🔥🙈🔥🙈🔥🙈🔥🙈",
    "चल GK का question है तेरी मां कब कब chudi ? 🥵🔥\n\nOption\n1. पूरे दिन\n2. Opt 1\n3. Opt 2\n4. उपर्युक्त सभी",
    "तेरी मां को canteen में lejaa के चोदूं सबके सामने तो अच्छा लगेगा ?? 😎🔥",
    "𝐖ᴏ 𝐁𝐇ɪ 𝐊ʏᴀ 𝐆ᴏʟ𝐃ᴇɴ 𝐃ɪɴ 𝐓𝐇ᴇ 𝐉ᴀʙ 𝐓ᴇʀɪ 𝐌ᴀᴀ 𝐌ᴇʀ𝐞 𝐒ᴀᴛʜ 𝐒ᴏʏᴀ 𝐊ʀᴛɪ 𝐓𝐡𝐢 𝐎ʟᴅ 𝐌ᴇᴍᴏʀɪᴇs 😖💔","No matter what you replied Just तेरी मां रंडी" # ADD MORE SLIDE REPLY IF YOU WANT 
]

# ============================================================
# SHARED STATE  (all bots share these across threads)
# ============================================================
group_settings = {}   # {chat_id: {"prefix": "-", "speed": None}}
sudo_users = set()
global_flags = {}     # {(chat_id, loop_name): data} — checked by every bot's loops
flags_lock = threading.Lock()

# Thread-local: each bot thread tracks its own asyncio tasks
_tl = threading.local()

def _local_tasks():
    if not hasattr(_tl, "tasks"):
        _tl.tasks = {}
    return _tl.tasks

# ============================================================
# HELPERS
# ============================================================
def get_prefix(chat_id):
    return group_settings.get(chat_id, {}).get("prefix", "-")

def get_speed(chat_id, default):
    return group_settings.get(chat_id, {}).get("speed") or default

def is_owner(uid):
    return uid == OWNER_ID

def is_auth(uid):
    return uid == OWNER_ID or uid in sudo_users

def flag_key(chat_id, name):
    return (chat_id, name)

def set_flag(chat_id, name, data=True):
    with flags_lock:
        global_flags[flag_key(chat_id, name)] = data

def clear_flag(chat_id, name):
    with flags_lock:
        return global_flags.pop(flag_key(chat_id, name), None)

def flag_active(chat_id, name):
    return flag_key(chat_id, name) in global_flags

def get_flag(chat_id, name):
    return global_flags.get(flag_key(chat_id, name))

def all_flags_for_chat(chat_id):
    return [k[1] for k in global_flags if k[0] == chat_id]

# ============================================================
# MESSAGE HANDLER
# ============================================================
async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not update.message or not update.message.text:
        return

    uid  = update.effective_user.id
    cid  = update.effective_chat.id
    text = update.message.text.strip()
    pfx  = get_prefix(cid)

    # -setprefix  (owner only)
    if text.startswith(pfx + "setprefix"):
        if is_owner(uid):
            await cmd_setprefix(update, cid, text, pfx)
        return

    if not is_auth(uid):
        return

    # ---------- settings ----------
    if text.startswith(pfx + "setspeed"):
        await cmd_setspeed(update, cid, text, pfx)

    # ---------- sudo management (owner only) ----------
    elif text.startswith(pfx + "addhomie") and is_owner(uid):
        await cmd_addhomie(update, text, pfx)
    elif text.startswith(pfx + "remhomie") and is_owner(uid):
        await cmd_remhomie(update, text, pfx)
    elif text.lower().startswith(pfx + "listhomie"):
        await cmd_listhomie(update)

    # ---------- utility ----------
    elif text.lower() in (pfx + "latency", pfx + "ping"):
        await cmd_latency(update)
    elif text.lower() == pfx + "work":
        await cmd_work(update, cid, pfx)
    elif text.lower() == pfx + "menu":
        await cmd_menu(update, pfx)
    elif text.lower() == pfx + "admins" and is_owner(uid):
        await cmd_admins(update, context, cid)

    # ---------- NC commands ----------
    elif text.startswith(pfx + "gojonc1"):
        base = text[len(pfx + "gojonc1"):].strip()
        await start_nc(update, context, cid, "gojonc1", base, pfx,
                       COUNTRY_EMOJIS, lambda e, b: f"{e} {b} {e}", default_spd=0.1)

    elif text.startswith(pfx + "gojonc2"):
        base = text[len(pfx + "gojonc2"):].strip()
        await start_nc(update, context, cid, "gojonc2", base, pfx,
                       FIRE_WATER_EMOJIS, lambda e, b: f"{e} {b} {e}", default_spd=0.1)

    elif text.startswith(pfx + "gojomoonnc3 "):
        base = text[len(pfx + "gojomoonnc3 "):].strip()
        await start_nc(update, context, cid, "gojomoonnc3 ", base, pfx,
                       MOON_EMOJIS, lambda e, b: f"{e} {b} {e}", default_spd=0.1)

    elif text.startswith(pfx + "gojonc4"):
        base = text[len(pfx + "gojonc4"):].strip()
        await start_nc(update, context, cid, "gojonc4", base, pfx,
                       HEART_EMOJIS, lambda e, b: f"{b} ᴛᴇʀɪ ʙʜᴇɴ ʀᴀɴᴅ ({e})", default_spd=0.1)

    elif text.startswith(pfx + "gojonc5"):
        base = text[len(pfx + "gojonc5"):].strip()
        await start_nc(update, context, cid, "gojonc5", base, pfx,
                       HEART_EMOJIS, lambda e, b: f"{b} {e}", default_spd=0.1)

    # ---------- gojogodmode (gojonc4 NC + iraid spam simultaneously @ 0.1s) ----------
    elif text.startswith(pfx + "gojogodmode"):
        base = text[len(pfx + "gojogodmode"):].strip()
        await cmd_gojogodmode(update, context, cid, base, pfx)

    # ---------- spam ----------
    elif text.startswith(pfx + "iraid"):
        base = text[len(pfx + "iraid"):].strip()
        await cmd_iraid(update, context, cid, base, pfx)

    # ---------- slide ----------
    elif text.startswith(pfx + "slay"):
        await cmd_slay(update, context, cid, pfx)

    # ---------- stop ----------
    elif text.startswith(pfx + "stop"):
        name = text[len(pfx + "stop"):].strip()
        await cmd_stop(update, cid, name, pfx)


# ============================================================
# COMMAND IMPLEMENTATIONS
# ============================================================

async def cmd_setprefix(update, cid, text, old_pfx):
    new_pfx = text[len(old_pfx + "setprefix"):].strip()
    if not new_pfx:
        await update.message.reply_text("Usage: -setprefix <new_prefix>")
        return
    if cid not in group_settings:
        group_settings[cid] = {}
    group_settings[cid]["prefix"] = new_pfx
    await update.message.reply_text(f"✅ Prefix changed to: {new_pfx}")


async def cmd_setspeed(update, cid, text, pfx):
    val = text[len(pfx + "setspeed"):].strip()
    try:
        speed = float(val)
        if cid not in group_settings:
            group_settings[cid] = {}
        group_settings[cid]["speed"] = speed
        await update.message.reply_text(f"✅ Speed set to {speed}s for this group")
    except ValueError:
        await update.message.reply_text(f"Usage: {pfx}setspeed 0.3")


async def cmd_addhomie(update, text, pfx):
    uid = _resolve_user(update, text, pfx + "addhomie")
    if uid is None:
        await update.message.reply_text(f"Usage: {pfx}addhomie <user_id> or reply to a message")
        return
    sudo_users.add(uid)
    await update.message.reply_text(f"✅ Added {uid} as homie (sudo)")


async def cmd_remhomie(update, text, pfx):
    uid = _resolve_user(update, text, pfx + "remhomie")
    if uid is None:
        await update.message.reply_text(f"Usage: {pfx}remhomie <user_id> or reply to a message")
        return
    sudo_users.discard(uid)
    await update.message.reply_text(f"✅ Removed {uid} from homies")


def _resolve_user(update, text, cmd):
    if update.message.reply_to_message:
        return update.message.reply_to_message.from_user.id
    rest = text[len(cmd):].strip()
    try:
        return int(rest)
    except (ValueError, TypeError):
        return None


async def cmd_listhomie(update):
    lines = [
        f"👑 Owner",
        f"   └ {OWNER_ID}",
        "",
        f"🤝 Homies (Sudo)",
    ]
    if sudo_users:
        for u in sudo_users:
            lines.append(f"   └ {u}")
    else:
        lines.append("   └ None")
    await update.message.reply_text("\n".join(lines))


async def cmd_latency(update):
    t = time.monotonic()
    msg = await update.message.reply_text("🏓 Pinging...")
    ms = round((time.monotonic() - t) * 1000)
    await msg.edit_text(f"🏓 Pong! {ms}ms")


async def cmd_work(update, cid, pfx):
    loops = all_flags_for_chat(cid)
    if not loops:
        await update.message.reply_text("📭 No active loops in this group")
        return
    lines = ["🔄 Active loops:"]
    for name in loops:
        lines.append(f"  • {name}  →  {pfx}stop{name}")
    await update.message.reply_text("\n".join(lines))


async def cmd_menu(update, pfx):
    menu = (
        "╭───────✦──────╮\n"
        "  👑𝐺ꪮ꠹ꪮ𝐁ᴏᴛ 𝐌ᴇɴᴜ 👑\n"
        "╰───────✦──────╯\n"
        "\n"
        "▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔\n"
        "🎀 ➥ •  𝐍ᴀᴍᴇ 𝐂ʜᴀɴɢᴇ 𝐋ᴏᴏᴘs \n"
        "▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔\n"
        f"-> {pfx}gojonc1 \n"
        f"-> {pfx}gojonc2\n"
        f"-> {pfx}gojomoonnc3  \n"
        f"-> {pfx}gojonc4\n"
        f"-> {pfx}gojonc5 \n"
        "▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔\n"
        "🎀 ➥ • 𝐒ᴛᴏᴘ 𝐍ᴀᴍᴇ 𝐂ʜᴀɴɢᴇ \n"
        "▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔\n"
        f"-> {pfx}stopgojonc1 \n"
        f"-> {pfx}stopgojonc2 \n"
        f"-> {pfx}stopgojomoonnc3 \n"
        f"-> {pfx}stopgojonc4\n"
        f"-> {pfx}stopgojonc5 \n"
        "\n"
        "▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔\n"
        "🎀 ➥ • 𝐒ᴘᴀᴍ - 𝐒ʟɪᴅᴇ  𝐂ᴏᴍᴍᴀɴᴅs \n"
        "▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔\n"
        f"-> {pfx}iraid \n"
        f"-> {pfx}slay \n"
        "\n"
        "▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔\n"
        "🎀 ➥ • 𝐒ᴛᴏᴘ 𝐒ᴘᴀᴍ 𝐒ʟɪᴅᴇ  𝐂ᴏᴍᴍᴀɴᴅs \n"
        "▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔\n"
        f"-> {pfx}stopiraid \n"
        f"-> {pfx}stopslay\n"
        "\n"
        "▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔\n"
        "🎀 ➥ • 𝐆ᴏᴅ 𝐌ᴏᴅᴇ \n"
        "▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔\n"
        f"-> {pfx}gojogodmode \n"
        f"-> {pfx}stopgojogodmode \n"
        "\n"
        "▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔\n"
        "🎀 ➥ • 𝐔ᴛɪʟɪᴛʏ \n"
        "▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔\n"
        f"-> {pfx}ping \n"
        f"-> {pfx}setprefix \n"
        f"-> {pfx}setspeed \n"
        f"-> {pfx}work \n"
        f"-> {pfx}addhomie \n"
        f"-> {pfx}remhomie \n"
        f"-> {pfx}listhomie \n"
        f"-> {pfx}admins\n"
        "\n"
        "▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔\n"
        f"   🫧• Dᴇғᴀᴜʟᴛ Pʀᴇғɪx {pfx} • 🫧\n"
        " 🌷• 𝐌ᴀ𝐃ᴇ 𝐁ʏ 𝐺ꪮ꠹ꪮ• 🌷\n"
        "▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔"
    )
    await update.message.reply_text(menu)


async def cmd_admins(update, context, cid):
    results = []
    for token in BOT_TOKENS:
        token = token.strip()
        if not token or token.startswith("TOKEN"):
            continue
        bot_id = int(token.split(":")[0])
        try:
            await context.bot.promote_chat_member(
                chat_id=cid,
                user_id=bot_id,
                can_change_info=True,
                can_delete_messages=True,
                can_invite_users=True,
                can_restrict_members=True,
                can_pin_messages=True,
                can_manage_chat=True,
            )
            results.append(f"✅ Bot {bot_id} → admin")
        except Exception as e:
            results.append(f"❌ Bot {bot_id} → {e}")
    await update.message.reply_text("\n".join(results))


# ============================================================
# NC  (name-change loop)
# ============================================================

async def start_nc(update, context, cid, name, base, pfx,
                   emojis, fmt_fn, default_spd=0.5):
    if not base:
        await update.message.reply_text(f"Usage: {pfx}{name} <BASE_TEXT>")
        return

    tasks = _local_tasks()
    key   = flag_key(cid, name)

    if flag_active(cid, name):
        task = tasks.get(key)
        if task and not task.done():
            await update.message.reply_text(
                f"Already running! Send {pfx}stop{name} to stop")
            return

    set_flag(cid, name, base)
    await update.message.reply_text(f"✅ {name} started")

    task = asyncio.create_task(
        _nc_loop(context, cid, name, base, emojis, fmt_fn, default_spd))
    tasks[key] = task


async def _nc_loop(context, cid, name, base, emojis, fmt_fn, default_spd,
                   flag_name=None):
    # flag_name lets godmode control this loop with a different flag
    watch = flag_name or name
    idx   = 0
    try:
        while flag_active(cid, watch):
            emoji = emojis[idx % len(emojis)]
            title = fmt_fn(emoji, base)
            try:
                await context.bot.set_chat_title(cid, title)
            except Exception as e:
                logger.debug(f"[{name}] set_chat_title error: {e}")
                await asyncio.sleep(3)
                continue
            idx += 1
            await asyncio.sleep(get_speed(cid, default_spd))
    except asyncio.CancelledError:
        pass
    finally:
        _local_tasks().pop(flag_key(cid, name), None)


# ============================================================
# SPAM  (-iraid)
# ============================================================

async def cmd_iraid(update, context, cid, base, pfx):
    if not base:
        await update.message.reply_text(f"Usage: {pfx}iraid <BASE_TEXT>")
        return

    tasks = _local_tasks()
    key   = flag_key(cid, "iraid")

    if flag_active(cid, "iraid"):
        task = tasks.get(key)
        if task and not task.done():
            await update.message.reply_text(
                f"Raid already running! Send {pfx}stopiraid to stop")
            return

    set_flag(cid, "iraid", base)
    await update.message.reply_text(f"⚔️ Raid started with target: {base}")

    task = asyncio.create_task(_iraid_loop(context, cid, base))
    tasks[key] = task


async def _iraid_loop(context, cid, base, flag_name="iraid"):
    try:
        while flag_active(cid, flag_name):
            tmpl = random.choice(SPAM_TEXTS)
            msg  = tmpl.replace("<target>", base)
            try:
                await context.bot.send_message(cid, msg)
            except Exception as e:
                logger.debug(f"[iraid] error (retrying): {e}")
                await asyncio.sleep(3)
                continue
            await asyncio.sleep(get_speed(cid, 0.1))
    except asyncio.CancelledError:
        pass
    finally:
        _local_tasks().pop(flag_key(cid, flag_name), None)


# ============================================================
# gojoGODMODE  (-gojogodmode)  — gojonc4 NC + iraid spam at 0.1s, zero wait
# ============================================================

async def cmd_gojogodmode(update, context, cid, base, pfx):
    if not base:
        await update.message.reply_text(f"Usage: {pfx}gojogodmode <TEXT>")
        return

    tasks = _local_tasks()
    gkey  = flag_key(cid, "gojogodmode")

    if flag_active(cid, "gojogodmode"):
        t1 = tasks.get(flag_key(cid, "rgm_nc"))
        t2 = tasks.get(flag_key(cid, "rgm_raid"))
        if (t1 and not t1.done()) or (t2 and not t2.done()):
            await update.message.reply_text(
                f"Already in godmode! Send {pfx}stopgojogodmode to stop")
            return

    # Single controlling flag — both loops watch this
    set_flag(cid, "gojogodmode", base)
    await update.message.reply_text(
        f"💥 gojoGODMODE ON\n"
        f"• NC (gojonc4) → changing group name\n"
        f"• Raid (iraid) → flooding chat\n"
        f"• Speed → 0.1s  |  No delays\n"
        f"• Stop → {pfx}stopgojogodmode")

    # NC task: gojonc4 style, checks "gojogodmode" flag
    t_nc = asyncio.create_task(
        _nc_loop(
            context, cid,
            name="rgm_nc",
            base=base,
            emojis=HEART_EMOJIS,
            fmt_fn=lambda e, b: f"{b} ᴛᴇʀɪ ʙʜᴇɴ ʀᴀɴᴅ ({e})",
            default_spd=0.1,
            flag_name="gojogodmode",   # watches godmode flag
        )
    )

    # Raid task: iraid style, checks "gojogodmode" flag
    t_raid = asyncio.create_task(
        _iraid_loop(context, cid, base, flag_name="gojogodmode")
    )

    tasks[flag_key(cid, "rgm_nc")]   = t_nc
    tasks[flag_key(cid, "rgm_raid")] = t_raid


# ============================================================
# SLIDE  (-slay)
# ============================================================

async def cmd_slay(update, context, cid, pfx):
    if not update.message.reply_to_message:
        await update.message.reply_text(
            "Reply to a message to slay that user!")
        return

    target_msg_id = update.message.reply_to_message.message_id
    tasks = _local_tasks()
    key   = flag_key(cid, "slay")

    if flag_active(cid, "slay"):
        task = tasks.get(key)
        if task and not task.done():
            await update.message.reply_text(
                f"Already slaying! Send {pfx}stopslay to stop")
            return

    set_flag(cid, "slay", target_msg_id)
    await update.message.reply_text("🗡️ Slay started!")

    task = asyncio.create_task(_slay_loop(context, cid, target_msg_id))
    tasks[key] = task


async def _slay_loop(context, cid, target_msg_id):
    try:
        while flag_active(cid, "slay"):
            text = random.choice(SLIDE_TEXTS)
            try:
                await context.bot.send_message(
                    cid, text, reply_to_message_id=target_msg_id)
            except Exception as e:
                logger.debug(f"[slay] error: {e}")
                await asyncio.sleep(3)
                continue
            await asyncio.sleep(get_speed(cid, 0.5))
    except asyncio.CancelledError:
        pass
    finally:
        _local_tasks().pop(flag_key(cid, "slay"), None)


# ============================================================
# STOP
# ============================================================

async def cmd_stop(update, cid, name, pfx):
    if not name:
        await update.message.reply_text(
            f"Usage: {pfx}stop<loop_name>  e.g. {pfx}stopiraid")
        return

    removed = clear_flag(cid, name)

    # Cancel main task (if stored under this name)
    tasks = _local_tasks()
    task = tasks.pop(flag_key(cid, name), None)
    if task and not task.done():
        task.cancel()

    # Godmode: also cancel its two sub-tasks and clean up
    if name == "gojogodmode":
        for sub in ("rgm_nc", "rgm_raid"):
            st = tasks.pop(flag_key(cid, sub), None)
            if st and not st.done():
                st.cancel()

    if removed is not None:
        await update.message.reply_text(f"✅ Stopped: {name}")
    else:
        await update.message.reply_text(
            f"❌ No active loop: {name}\nUse {pfx}work to see active loops")


# ============================================================
# MULTI-TOKEN RUNNER
# ============================================================

def _run_bot(token, bot_num):
    async def _start():
        app = Application.builder().token(token).build()
        app.add_handler(MessageHandler(filters.TEXT, handle_message))
        await app.initialize()
        await app.start()
        await app.updater.start_polling()
        print(f"✅ Bot {bot_num} online")
        try:
            while True:
                await asyncio.sleep(3600)
        except (asyncio.CancelledError, KeyboardInterrupt):
            pass
        finally:
            try: await app.updater.stop()
            except Exception: pass
            try: await app.stop()
            except Exception: pass
            try: await app.shutdown()
            except Exception: pass

    loop = asyncio.new_event_loop()
    asyncio.set_event_loop(loop)
    try:
        loop.run_until_complete(_start())
    except Exception as e:
        print(f"❌ Bot {bot_num} crashed: {e}")
    finally:
        loop.close()


def main():
    print("=" * 45)
    print("   𝐺ꪮ꠹ꪮ 𝐁ᴏ𝐓s 𝐁ʏ @G_O_J_O_7_X -🛑")
    print(f"   Owner ID : {OWNER_ID}")
    print("=" * 45)

    tokens = [t for t in BOT_TOKENS
              if t.strip() and not t.strip().startswith("TOKEN")]
    print(f"   Tokens   : {len(tokens)}")
    print("=" * 45)

    if not tokens:
        print("No valid tokens found!")
        return

    threads = []
    for i, token in enumerate(tokens, 1):
        t = threading.Thread(
            target=_run_bot, args=(token, i),
            daemon=True, name=f"Bot-{i}")
        t.start()
        threads.append(t)
        time.sleep(0.3)

    print("All bots started! Ctrl+C to stop.\n")
    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        print("Shutting down...")


if __name__ == "__main__":
    main()
