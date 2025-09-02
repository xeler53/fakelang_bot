import asyncio
from aiogram import Bot, Dispatcher, F
from aiogram.types import Message
from aiogram.filters.command import Command
from aiogram.types import InlineQuery,InlineQueryResultArticle, InputTextMessageContent

from translator import Translator
from languages import OrkishLanguage, MinionLanguage, ElvishLanguage
from config import BOT_TOKEN

language_dictionary = [
    [],
    ['a', 'n', 'g', 'o', 'l'],
    ['Ha', 'Ko', 'No', 'Mu', 'Ag', 'Ka',' Gi', 'ii'],
    ['lok', 'tar', 'kaz', 'ruk', 'kek', 'mog', 'zug', 'gul','nuk','aaz', 'kil','ogg'],
    ['rega', 'nogu', 'tago', 'uruk', 'kagg', 'zaga', 'grom', 'ogar', 'gesh', 'thok'],
    ['regas', 'nogah', 'kazum', 'magan', 'no\'bu', 'golar', 'throm', 'zugas'],
    ['thrakk', 'revash', 'nakazz', 'moguna', 'no\'gor', 'gothha', 'raznos', 'ogerin'],
    ['lok\'tar', 'gullrok', 'kazreth', 'tov\'osh', 'zil\'nok', 'rath\'is', 'kil\'azi']
]
minion_language = [
    [],
    ["a", "e", "i", "o", "u", "y"],
    ["ba", "pa", "ka", "ta", "be", "pe", "ke", "te", "bi", "pi", "ki", "ti", "bo", "po", "ko", "to", "bu", "pu", "ku", "tu", "la", "le", "li", "lo", "lu"],
    ["pok", "poo", "pee", "dul", "sae", "mee", "laa", "lil", "tok", "bop", "bip"],
    ["baba", "papa", "kaka", "tata", "pipi", "koko", "toto", "bido", "paka", "bidu", "poka"],
    ["bello", "paratu", "papoy", "chasy", "banaa", "bepoo", "gusto", "under", "pivet"],
    ["banana", "papaya", "kokoa", "babama", "papapa", "gelato", "kanpai", "paratu", "popopo", "lalala", "lemlem", "madoca", "tankyu"],
    ["bananaa", "lukatyu", "pooopoo", "boooooo", "bossiba", "stinkii", "bananin"]
]
translator = Translator()

bot = Bot(token=BOT_TOKEN)

dp = Dispatcher()

languages = [MinionLanguage, OrkishLanguage, ElvishLanguage]

@dp.message(Command("start"))
async def start_message(message: Message):
    await message.answer("Я бот, который переводит. Используй меня только в чатах через @")

@dp.message(F.text)
async def translate_message(message: Message):
    await message.answer("Не пиши мне")

def create_language_message(language_name: str, text: str):
    return f"({language_name}) {text}"

@dp.inline_query()
async def show_languages(inline_query: InlineQuery):
    if len(inline_query.query) == 0:
        return

    results = []
    for lang in languages:
        results.append(InlineQueryResultArticle(
            id=lang.name,
            title=lang.name,
            description=lang.description,
            input_message_content=InputTextMessageContent(
                message_text=create_language_message(lang.name, translator.translate_text(inline_query.query, lang))
            )
        ))

    await inline_query.answer(results, is_personal=True)

async def main():
    await dp.start_polling(bot)

print("Starting bot")

asyncio.run(main())