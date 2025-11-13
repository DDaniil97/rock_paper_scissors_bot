from aiogram.types import ReplyKeyboardMarkup, KeyboardButton
from aiogram.utils.keyboard import ReplyKeyboardBuilder

from lexicon.lexicon import LEXICON_RU

yes_but = KeyboardButton(text=LEXICON_RU['yes_button'])
not_but = KeyboardButton(text=LEXICON_RU['no_button'])

yes_no_kb = ReplyKeyboardBuilder()
yes_no_kb.row(yes_but, not_but)

yes_no_kbb = yes_no_kb.as_markup(one_time_keyboard=True, resize_keyboard=True)


button_1 = KeyboardButton(text=LEXICON_RU["rock"])
button_2 = KeyboardButton(text=LEXICON_RU["scissors"])
button_3 = KeyboardButton(text=LEXICON_RU["paper"])

game_kb = ReplyKeyboardMarkup(keyboard=[[button_1], [button_2], [button_3]], resize_keyboard=True)


