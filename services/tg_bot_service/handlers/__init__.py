from aiogram import Router
from aiogram.filters import Command

from .apartment_handler import cmd_get_apartments
from .search_handler import cmd_search
from .start_handler import cmd_start

router = Router()

router.message.register(cmd_start, Command('start'))
router.message.register(cmd_search, Command('search'))
router.message.register(cmd_get_apartments, Command('get_apartments'))
