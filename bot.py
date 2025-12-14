from aiogram import Bot, Dispatcher, executor, types							
import sqlite3							
"TOKEN = ""8363673738:AAH0WacOP2Mf_MQ9_gCiYNBSS2MfPYvKmKY"""							
bot = Bot(token=TOKEN)							
dp = Dispatcher(bot)							
"db = sqlite3.connect(""database.db"", check_same_thread=False)"							
sql = db.cursor()							
"sql.execute("""""""							
CREATE TABLE IF NOT EXISTS users(							
user_id INTEGER PRIMARY KEY,							
ads INTEGER DEFAULT 0,							
balance REAL DEFAULT 0,							
wallet TEXT							
)							
""""""")"							
db.commit()							
@dp.message_handler(commands=['start'])							
async def start(m: types.Message):							
"sql.execute(""INSERT OR IGNORE INTO users(user_id) VALUES(?)"","							
(m.from_user.id,))							
db.commit()							
await m.answer(							
"""🤖 ERNINIG BOT\n\n"""							
"""🎯 18 Ads = 0.01 USDT\n"""							
"""▶️ Watch ads & earn crypto"""							
)							
@dp.message_handler(commands=['done'])							
async def done(m: types.Message):							
"sql.execute(""SELECT ads,balance FROM users WHERE user_id=?"","							
(m.from_user.id,))							
ads,balance = sql.fetchone()							
ads += 1							
if ads % 18 == 0:							
balance += 0.01							
"sql.execute(""UPDATE users SET ads=?,balance=? WHERE user_id=?"","							
(ads,balance,m.from_user.id))							
db.commit()							
"await m.answer(f""✅ Ads Counted\n📊 Ads: {ads}\n💰 Balance: {balance:.2f} USDT"")"							
@dp.message_handler(commands=['setwallet'])							
async def setwallet(m: types.Message):							
wallet = m.text.split(maxsplit=1)[1]							
"sql.execute(""UPDATE users SET wallet=? WHERE user_id=?"","							
(wallet,m.from_user.id))							
db.commit()							
"await m.answer(""👛 Wallet saved successfully"")"							
@dp.message_handler(commands=['withdraw'])							
async def withdraw(m: types.Message):							
"sql.execute(""SELECT balance,wallet FROM users WHERE user_id=?"","							
(m.from_user.id,))							
balance,wallet = sql.fetchone()							
if balance < 1:							
"await m.answer(""❌ Minimum withdraw is 1 USDT"")"							
return							
"if wallet == """":"							
"await m.answer(""❌ Please set wallet first"")"							
return							
"await m.answer(""💸 Auto withdraw processing (Crypto API)"")"							
