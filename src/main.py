""" Main entry point for the game bot """

import keyboard

from src.system import launch_loop, interruptible_wait_until, interruptible_sleep
from src.listener import get_zqsde_move
from src.execution import execute_move, execute_inverse_move
from src.helpers import load_json
from src.actions import collect, fight, peche_ocr, fight_attirance, defend_wait
from src.ocr import take_screen_zone, predict_text
from src.click_move import go_to_fleur


def main_for_bois_cereales():
    """
    Se rendre champs des ingalsses
    en 7,8, se placer dans le coin au dessus du zaap
    """
    move_bois = load_json("zqsde_move_bois.json")
    execute_move(move=move_bois)
    interruptible_wait_until(6)
    move_coin = load_json("zqsde_move_back_coin.json")
    execute_move(move=move_coin)
    # move_cereales = load_json("zqsde_move_cereales.json")
    move_cereales = load_json("zqsde_move_cereales2.json")
    execute_move(move=move_cereales)

def main_for_peche_astrub():
    """
    Se rendre à Astrub et aller au milieu du lac
    """
    move_top = load_json("zqsde_move_peche_top.json")
    move_bot = load_json("zqsde_move_peche_bot.json")
    list_is_fish = []

    interruptible_sleep(1)
    is_fish = peche_ocr()
    list_is_fish.append(is_fish)
    while any(list_is_fish[-3:]):
        is_fish = peche_ocr()
        list_is_fish.append(is_fish)

    if not any(list_is_fish[-3:]):
        execute_move(move=move_bot)
        interruptible_sleep(2)

    list_is_fish = []
    is_fish = peche_ocr()
    list_is_fish.append(is_fish)
    while any(list_is_fish[-3:]):
        is_fish = peche_ocr()
        list_is_fish.append(is_fish)
    
    if not any(list_is_fish[-3:]):
        execute_move(move=move_top)
        interruptible_sleep(120)


def main_for_peche_amakna():
    """
    Se rendre en 9,18 et aller dans le renfoncement de l'étang
    """
    # move_bot = load_json("zqsde_move_peche_amakna_bot.json")
    
    fight()
    go_to_fleur()

    interruptible_sleep(1)
    keyboard.press("z")
    interruptible_sleep(0.3)
    keyboard.release("z")
    fight()

    list_is_fish = []
    is_fish = peche_ocr()
    list_is_fish.append(is_fish)
    while any(list_is_fish[-3:]):
        is_fish = peche_ocr()
        list_is_fish.append(is_fish)
        fight_attirance()

    if not any(list_is_fish[-3:]):
        fight()
        go_to_fleur()

        interruptible_sleep(1)
        keyboard.press("s")
        interruptible_sleep(2)
        keyboard.release("s")
        fight()

    list_is_fish = []
    is_fish = peche_ocr()
    list_is_fish.append(is_fish)
    while any(list_is_fish[-3:]):
        is_fish = peche_ocr()
        list_is_fish.append(is_fish)
        fight_attirance()
    
    if not any(list_is_fish[-3:]):
        
        go_to_fleur()
        interruptible_sleep(1)
        keyboard.press("d")
        interruptible_sleep(1.5)
        keyboard.release("d")
        fight()

    list_is_fish = []
    is_fish = peche_ocr()
    list_is_fish.append(is_fish)
    while any(list_is_fish[-3:]):
        is_fish = peche_ocr()
        list_is_fish.append(is_fish)
        fight_attirance()
    
    if not any(list_is_fish[-3:]):
        go_to_fleur()
        interruptible_sleep(1)
        keyboard.press("s")
        interruptible_sleep(2)
        keyboard.release("s")
        interruptible_sleep(0.5)
        keyboard.press("d")
        interruptible_sleep(1.4)
        keyboard.release("d")
        fight()

    list_is_fish = []
    is_fish = peche_ocr()
    list_is_fish.append(is_fish)
    while any(list_is_fish[-3:]):
        is_fish = peche_ocr()
        list_is_fish.append(is_fish)
        fight_attirance()

    if not any(list_is_fish[-3:]):
        fight()
        interruptible_sleep(1)
        keyboard.press("q")
        interruptible_sleep(3)
        keyboard.release("q")
        defend_wait(150)
        # keyboard.press_and_release("à")



# MOVE = load_json("zqsde_move_bois2.json")

@launch_loop
def main():

    # LISTENER PART
    # get_zqsde_move(name="peche_top")

    # EXECUTION PART
    # execute_move(move=MOVE)
    # interruptible_wait_until(2)
    # execute_inverse_move(move=MOVE)
    # interruptible_wait_until(120)

    # main_for_bois_cereales()
    # main_for_peche_astrub()
    main_for_peche_amakna()

    # BASIC COLLECT
    # collect()


main()
# SCRIPT EXECUTION
# COMMAND: python -m src.main.py
