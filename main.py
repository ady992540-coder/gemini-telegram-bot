import logging
import os
import google.generativeai as genai
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes

# 📝 Tải biến môi trường
TELEGRAM_BOT_TOKEN = os.getenv('TELEGRAM_BOT_TOKEN')
GEMINI_API_KEY = os.getenv('GEMINI_API_KEY')
PORT = int(os.getenv('PORT', 8080))  # Railway cần port

# ✅ Kiểm tra token
if not TELEGRAM_BOT_TOKEN:
    print("❌ Thiếu TELEGRAM_BOT_TOKEN")
    exit(1)
    
if not GEMINI_API_KEY:
    print("❌ Thiếu GEMINI_API_KEY")
    exit(1)

# 📝 Thiết lập logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# 🚀 Khởi tạo Gemini AI
genai.configure(api_key=GEMINI_API_KEY)
model = genai.GenerativeModel('gemini-1.5-flash')

# 🎉 Lệnh /start
async def start_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    welcome_message = """🤖 Xin chào! Tôi là Gemini AI Bot!

🌟 Tôi có thể giúp bạn:
• ❓ Trả lời câu hỏi
• ✍️ Viết văn bản  
• 🧮 Tính toán
• 💡 Giải thích kiến thức
• 💬 Trò chuyện

Chỉ cần gửi tin nhắn cho tôi! 😊"""
    
    await update.message.reply_text(welcome_message)
    logger.info(f"🎉 User {update.effective_user.first_name} started bot")

# ❓ Lệnh /help  
async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    help_message = """📚 HƯỚNG DẪN SỬ DỤNG

🎯 Lệnh:
• /start - Bắt đầu
• /help - Hướng dẫn này

💬 Ví dụ câu hỏi:
• "Giải thích về Python"
• "Viết thơ về mùa xuân" 
• "Tính 25 x 34"
• "Dịch Hello sang tiếng Việt"

Gửi tin nhắn bất kỳ và tôi sẽ trả lời! 🚀"""
    
    await update.message.reply_text(help_message)

# 💬 Xử lý tin nhắn
async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    try:
        user_message = update.message.text
        user_name = update.effective_user.first_name or "User"
        
        logger.info(f"📩 {user_name}: {user_message}")
        
        await update.message.reply_text("🤔 Đang suy nghĩ...")
        
        prompt = f"""Bạn là trợ lý AI thông minh và thân thiện.
Hãy trả lời câu hỏi sau bằng tiếng Việt một cách chi tiết và dễ hiểu:

{user_message}"""
        
        response = model.generate_content(prompt)
        
        if response.text:
            max_length = 4000
            response_text = response.text
            
            if len(response_text) <= max_length:
                await update.message.reply_text(response_text)
            else:
                parts = [response_text[i:i + max_length] 
                        for i in range(0, len(response_text), max_length)]
                
                for part in parts:
                    await update.message.reply_text(part)
        else:
            await update.message.reply_text("😅 Xin lỗi, tôi không thể trả lời câu hỏi này.")
            
    except Exception as e:
        logger.error(f"❌ Lỗi: {e}")
        await update.message.reply_text(f"😔 Có lỗi xảy ra: {str(e)}")

# 🚀 Hàm main cho Railway
def main():
    print("🤖 Bot đang khởi động trên Railway...")
    
    app = Application.builder().token(TELEGRAM_BOT_TOKEN).build()
    
    app.add_handler(CommandHandler("start", start_command))
    app.add_handler(CommandHandler("help", help_command))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))
    
    print("✅ Bot đã sẵn sàng!")
    
    # Chạy với webhook cho Railway
    app.run_polling(allowed_updates=Update.ALL_TYPES)

if __name__ == '__main__':
    main()