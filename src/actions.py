import keyboard
import pyautogui

from src.system import interruptible_sleep

def collect() -> None:
    keyboard.press_and_release('e')
    interruptible_sleep(4)

def fight_stationary() -> None:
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

