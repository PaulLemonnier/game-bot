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
    print(texts)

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
                # break
                return True
            interruptible_sleep(0.2)

    else: 
        # INFO: No fish found
        # interruptible_sleep(10)
        return False
