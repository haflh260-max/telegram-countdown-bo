import asyncio
from datetime import datetime
import pytz
from telegram import Bot

# ✅ توكن البوت
TOKEN = "8280625137:AAHlPMDYTFdFfwNiNISe_eNAP0Ics2eFSOg"

# ✅ آيدي القناة
CHAT_ID = -1002384831673

# توقيت بغداد والموعد الهدف (21-09-2025، 08:00 صباحاً)
baghdad = pytz.timezone("Asia/Baghdad")
target_time = baghdad.localize(datetime(2025, 9, 21, 8, 0, 0))

def make_text():
    now = datetime.now(baghdad)
    remaining = target_time - now
    if remaining.total_seconds() > 0:
        days = remaining.days
        hours, rem = divmod(remaining.seconds, 3600)
        minutes, seconds = divmod(rem, 60)
        return (
            "⭐️ العد التنازلي الرسمي\n\n"
            f"📅 الأيام المتبقية: {days}\n"
            f"⏰ الوقت المتبقي: {hours:02d}:{minutes:02d}:{seconds:02d}\n\n"
            "مع تحياتي، @u77ya"
        )
    else:
        return "⭐️ انتهى الوقت المحدد\n\nمع تحياتي، @u77ya"

async def run():
    bot = Bot(token=TOKEN)
    # أول رسالة
    message = await bot.send_message(chat_id=CHAT_ID, text="⏳ يتم تشغيل العداد...")
    while True:
        try:
            await bot.edit_message_text(
                chat_id=CHAT_ID,
                message_id=message.message_id,
                text=make_text()
            )
        except Exception as e:
            print("خطأ:", e)
        await asyncio.sleep(1)  # تحديث كل ثانية

if __name__ == "__main__":
    asyncio.run(run())
