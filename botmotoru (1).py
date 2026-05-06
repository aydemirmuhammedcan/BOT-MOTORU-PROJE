import asyncio
import ccxt
from telegram import Bot

# --- CONFIGURATION ---
TELEGRAM_TOKEN = ''
CHAT_ID = ''
COINS = ['BTC/USDT', 'ETH/USDT', 'SOL/USDT']
CHECK_INTERVAL = 15
THRESHOLD = 0.01

exchange = ccxt.binance()
bot = Bot(token=TELEGRAM_TOKEN)
last_prices = {coin: None for coin in COINS}

async def send_fancy_message(coin, old_price, new_price, change):
    emoji = "🚀" if change > 0 else "📉"
    color_box = "🟩" if change > 0 else "🟥"
    
    msg = (
        f"{emoji} *HAREKET: {coin}*\n"
        f"{color_box} *Fiyat:* `${new_price:,.2f}`\n"
        f"📊 *Değişim:* `% {change:+.2f}`"
    )
    
    try:
        await bot.send_message(chat_id=CHAT_ID, text=msg, parse_mode='Markdown')
        print(f"Log: Mesaj iletildi -> {coin}")
    except Exception as e:
        print(f"Send Error: {e}")

async def main():
    print("--- Sistem Baslatiliyor ---")
    
    try:
        await bot.send_message(chat_id=CHAT_ID, text="🚀 *Bot Motoru Ateslendi!*")
        print("Log: Baslangic mesaji gonderildi.")
    except Exception as e:
        print(f"Bot Hatasi: {e}")

    while True:
        try:
            for coin in COINS:
                ticker = exchange.fetch_ticker(coin)
                current_price = ticker['last']
                
                if last_prices[coin] is not None:
                    diff = ((current_price - last_prices[coin]) / last_prices[coin]) * 100
                    if abs(diff) >= THRESHOLD:
                        await send_fancy_message(coin, last_prices[coin], current_price, diff)
                        last_prices[coin] = current_price
                else:
                    last_prices[coin] = current_price
                    print(f"Log: {coin} verisi alindi.")
            
            await asyncio.sleep(CHECK_INTERVAL)
        except Exception as e:
            print(f"Hata: {e}")
            await asyncio.sleep(10)

if __name__ == "__main__":
    asyncio.run(main())