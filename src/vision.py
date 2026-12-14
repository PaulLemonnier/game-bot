import numpy as np
from time import perf_counter
import keyboard

from system import interruptible_sleep
from services.ocr import take_screen_zone, predict_text
from helpers import search_word_in_list


def peche():
    """Peche with OCR method"""

    interruptible_sleep(1)
    img = take_screen_zone()
    texts: list[str] = predict_text(img)

    # INFO: Possibility to fish
    if search_word_in_list(search_words=["pecher", "p&cher","echer","cher","chel"], words_list=texts):
        keyboard.press_and_release('e')

        # INFO: 5 secondes to check 'ferrage'
        wait_time_ferrage = 5
        previous_frame = img
        end_time = perf_counter() + wait_time_ferrage
        while perf_counter() < end_time:
            img = take_screen_zone()

            # INFO: if the screenshot is same wait and take new screenshot
            if previous_frame is not None and np.array_equal(img, previous_frame):
                interruptible_sleep(0.2)
                continue
            previous_frame = img
            texts: list[str] = predict_text(img)
            if search_word_in_list(search_words=["fer", "rer", "err"], words_list=texts):
                keyboard.press_and_release('e')
                return True
            interruptible_sleep(0.2)

    else: 
        # INFO: No fish found
        return False

def detect_salle(wanted_number: str):
    """Detect salle number with OCR method"""
    zone_num_salle = {'left': 999, 'top': 802, 'width': 39, 'height': 92}

    interruptible_sleep(1)
    img = take_screen_zone(zone=zone_num_salle)
    texts: list[str] = predict_text(img)

    # INFO: Search for the wanted number in the list of texts
    if search_word_in_list(search_words=[wanted_number], words_list=texts):
        return True
    else:
        # INFO: Not salle wanted_number
        return False

def detect_chat_message(words_to_search:list[str]):
    """Detects salle number with OCR method"""
    zone_chat = {'left': 18, 'top': 774, 'width': 525, 'height': 251}

    interruptible_sleep(1)
    img = take_screen_zone(zone=zone_chat)
    texts: list[str] = predict_text(img)
    print(texts)

    # INFO: Search for the wanted number in the list of texts
    if search_word_in_list(search_words=words_to_search, words_list=texts):
        return True
    else:
        return False


def detect_fight():
    """Detects whether a fight is in progress"""
    zone_fight = {'left': 787, 'top': 330, 'width': 345, 'height': 319}
    img = take_screen_zone(zone=zone_fight)
    texts: list[str] = predict_text(img)
    print(texts)

    # INFO: Search for the wanted number in the list of texts
    if search_word_in_list(search_words=["!", "+", "-", "0", "1", "2", "3", "4", "5", "6", "7", "8", "9","ralentissement"], words_list=texts):
        return True
    else:
        return False