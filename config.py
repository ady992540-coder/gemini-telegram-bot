import os
from dotenv import load_dotenv

# Tải các biến môi trường từ file .env
load_dotenv()

# 🔑 Lấy token và API key từ biến môi trường
TELEGRAM_BOT_TOKEN = os.getenv('TELEGRAM_BOT_TOKEN')
GEMINI_API_KEY = os.getenv('GEMINI_API_KEY')

# ✅ Kiểm tra xem có đủ thông tin không
if not TELEGRAM_BOT_TOKEN:
    raise ValueError("❌ Thiếu TELEGRAM_BOT_TOKEN trong file .env")
    
if not GEMINI_API_KEY:
    raise ValueError("❌ Thiếu GEMINI_API_KEY trong file .env")