""" Main entry point for the game bot """

import keyboard

from src.system import launch_loop, interruptible_sleep
from src.listener import get_zqsde_move
from src.execution import execute_move, execute_inverse_move
from src.helpers import load_json
from src.actions import collect, fight, peche_ocr, fight_attirance, defend_wait, move
from src.ocr import take_screen_zone, predict_text
from src.click_move import go_to_fleur


def main_for_bois_cereales():
    """
    Se rendre champs des ingalsses
    en 7,8, se placer dans le coin au dessus du zaap
    """
    move_bois = load_json("zqsde_move_bois.json")
    execute_move(move=move_bois)
    interruptible_sleep(6)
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

    interruptible_sleep(1)
    list_is_fish = [peche_ocr()]
    while any(list_is_fish[-3:]):
        is_fish = peche_ocr()
        list_is_fish.append(is_fish)

    execute_move(move=move_bot)
    interruptible_sleep(2)

    list_is_fish = [peche_ocr()]
    while any(list_is_fish[-3:]):
        is_fish = peche_ocr()
        list_is_fish.append(is_fish)
    
    execute_move(move=move_top)
    interruptible_sleep(120)


def main_for_peche_amakna():
    """
    Se rendre en 9,18 et aller dans le renfoncement de l'étang
    """
    
    fight()
    go_to_fleur()

    interruptible_sleep(1)
    move(key="z", duration=0.3, sleep_before=1, sleep_after=0)
    fight()

    
    list_is_fish = [peche_ocr()]
    while any(list_is_fish[-3:]):
        list_is_fish.append(peche_ocr())
        fight_attirance()

    fight()
    go_to_fleur()

    move(key="s", duration=2, sleep_before=1, sleep_after=0)
    fight()

    list_is_fish = [peche_ocr()]
    while any(list_is_fish[-3:]):
        list_is_fish.append(peche_ocr())
        fight_attirance()
    
        
    go_to_fleur()
    move(key="d", duration=1.5, sleep_before=1, sleep_after=0)
    fight()

    list_is_fish = [peche_ocr()]
    while any(list_is_fish[-3:]):
        list_is_fish.append(peche_ocr())
        fight_attirance()


    go_to_fleur()
    interruptible_sleep(1)
    move(key="s", duration=2, sleep_before=1, sleep_after=0)
    move(key="d", duration=1.6, sleep_before=0.5, sleep_after=0)
    fight()

    list_is_fish = [peche_ocr()]
    while any(list_is_fish[-3:]):
        list_is_fish.append(peche_ocr())
        fight_attirance()

    fight()
    move(key="q", duration=3, sleep_before=1, sleep_after=0)
    defend_wait(30)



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

    main_for_bois_cereales()
    # main_for_peche_astrub()
    # main_for_peche_amakna()

    # BASIC COLLECT
    # collect()


main()
# SCRIPT EXECUTION
# COMMAND: python -m src.main
