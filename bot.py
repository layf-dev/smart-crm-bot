import asyncio
import logging
from aiogram import Bot, Dispatcher, types
from aiogram.filters.command import Command
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup

# --- Configuration ---
# In production, use environment variables (e.g., from dotenv import load_dotenv)
BOT_TOKEN = "YOUR_TELEGRAM_BOT_TOKEN_HERE"

# --- Setup ---
logging.basicConfig(level=logging.INFO)
bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()

# --- FSM States for CRM Logic ---
class OrderForm(StatesGroup):
    client_name = State()
    service_type = State()
    contact_info = State()

# --- In-Memory Database (Replace with SQLAlchemy/PostgreSQL for production) ---
orders_db = []

# --- Handlers ---
@dp.message(Command("start"))
async def cmd_start(message: types.Message):
    await message.answer(
        "👋 Welcome to Smart CRM Bot!\n\n"
        "I can automate order processing and customer management.\n"
        "Commands:\n"
        "/new_order - Start a new customer order\n"
        "/analytics - View simple CRM analytics"
    )

@dp.message(Command("new_order"))
async def cmd_new_order(message: types.Message, state: FSMContext):
    await message.answer("📝 Let's create a new order. What is the client's name?")
    await state.set_state(OrderForm.client_name)

@dp.message(OrderForm.client_name)
async def process_name(message: types.Message, state: FSMContext):
    await state.update_data(client_name=message.text)
    await message.answer("What service do they need? (e.g., Security Audit, Parsing, Automation)")
    await state.set_state(OrderForm.service_type)

@dp.message(OrderForm.service_type)
async def process_service(message: types.Message, state: FSMContext):
    await state.update_data(service_type=message.text)
    await message.answer("Please provide their contact info (Phone or Telegram ID):")
    await state.set_state(OrderForm.contact_info)

@dp.message(OrderForm.contact_info)
async def process_contact(message: types.Message, state: FSMContext):
    data = await state.get_data()
    data['contact_info'] = message.text
    
    # Save to "Database"
    orders_db.append(data)
    
    await message.answer(
        f"✅ Order saved successfully!\n\n"
        f"👤 Client: {data['client_name']}\n"
        f"🛠 Service: {data['service_type']}\n"
        f"📞 Contact: {data['contact_info']}"
    )
    await state.clear()

@dp.message(Command("analytics"))
async def cmd_analytics(message: types.Message):
    if not orders_db:
        await message.answer("📊 No orders in the database yet.")
        return
        
    response = f"📊 CRM Analytics:\nTotal Orders: {len(orders_db)}\n\n"
    for idx, order in enumerate(orders_db, 1):
        response += f"#{idx} | {order['client_name']} | {order['service_type']}\n"
        
    await message.answer(response)

# --- Entry Point ---
async def main():
    print("🤖 Smart CRM Bot started...")
    await dp.start_polling(bot)

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except (KeyboardInterrupt, SystemExit):
        print("Bot stopped.")
