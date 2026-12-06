import numpy as np
from time import perf_counter
import keyboard
import pyautogui

from src.system import interruptible_sleep
from src.ocr import take_screen_zone, predict_text
from src.helpers import search_word_in_list

def collect() -> None:
    keyboard.press_and_release('e')
    interruptible_sleep(4)

def fight() -> None:
    interruptible_sleep(1)
    keyboard.press_and_release("é")
    interruptible_sleep(1)
    keyboard.press_and_release("&")
    interruptible_sleep(2)

def fight_attirance() -> None:
    interruptible_sleep(1)
    keyboard.press_and_release("&")
    interruptible_sleep(1)

def fight_intensive() -> None:
    interruptible_sleep(0.2)
    pyautogui.click(x=701, y=968) # pied du sacrieur
    interruptible_sleep(0.5)
    pyautogui.click(x=1215, y=968) # cac
    interruptible_sleep(0.2)
    keyboard.press_and_release("é") # épée volante
    interruptible_sleep(0.2)
    pyautogui.click(x=701, y=968) # pied du sacrieur
    interruptible_sleep(0.5)
    keyboard.press_and_release("&") # attirance
    interruptible_sleep(0.2)
    pyautogui.click(x=1082, y=968) # afflux
    # interruptible_sleep(0.4)
    # pyautogui.click(x=1148, y=962) # punition
    

def defend_wait(time: int) -> None:
    time_wait = 0
    while time_wait < time:
        time_wait += 7
        interruptible_sleep(7)
        keyboard.press_and_release("&")

def move(key: str, duration: float, sleep_before: float = 0.2, sleep_after: float = 0.2) -> None:
    """Move with key for duration"""
    interruptible_sleep(sleep_before)
    keyboard.press(key)
    interruptible_sleep(duration)
    keyboard.release(key)
    interruptible_sleep(sleep_after)

def peche_ocr():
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

