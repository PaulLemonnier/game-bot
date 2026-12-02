""" Main entry point for the game bot """

import keyboard
import pyautogui
from time import perf_counter

from src.system import launch_loop, interruptible_sleep
from src.listener import get_zqsde_move
from src.execution import execute_move, execute_inverse_move
from src.helpers import load_json
from src.actions import collect, fight, peche_ocr, fight_attirance, defend_wait, move, fight_intensive
from src.ocr import take_screen_zone, predict_text
from src.click_move import go_to_fleur

BASE_IMAGE_PATH = "src/data/screenshots/"

def main_for_bois_cereales():
    """
    Se rendre champs des ingalsses
    en 7,8, se placer dans le coin au dessus du zaap
    """
    move_bois = load_json("zqsde_move_bois.json")
    execute_move(move=move_bois)
    interruptible_sleep(7)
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




def main_for_dj_dc():

    # ENTREE
    try:
        pos_entrer = pyautogui.locateOnScreen(BASE_IMAGE_PATH + "bouton_entrer_dc.png", confidence=0.95, grayscale=True)
    except pyautogui.ImageNotFoundException:
        pos_entrer = None

    if pos_entrer:
        pyautogui.click(pyautogui.center(pos_entrer))
    interruptible_sleep(2)

    # SALLE 1
    move(key="d", duration=3, sleep_before=0, sleep_after=0.2)

    pos_sortie_salle = None
    while not pos_sortie_salle:
        try:
            pos_sortie_salle = pyautogui.locateOnScreen(BASE_IMAGE_PATH + "sortie_salle_1_dc.png", confidence=0.95, grayscale=True)
        except pyautogui.ImageNotFoundException:
            pos_sortie_salle = None
        if not pos_sortie_salle:
            fight_intensive()
    interruptible_sleep(1)
    pyautogui.click(pyautogui.center(pos_sortie_salle))
    interruptible_sleep(3)


    # SALLE 2
    move(key="d", duration=3, sleep_before=0, sleep_after=0.2)
    
    pos_sortie_salle = None
    while not pos_sortie_salle:
        try:
            pos_sortie_salle = pyautogui.locateOnScreen(BASE_IMAGE_PATH + "sortie_salle_2_dc.png", confidence=0.95, grayscale=True)
        except pyautogui.ImageNotFoundException:
            pos_sortie_salle = None
        if not pos_sortie_salle:
            fight_intensive()

    interruptible_sleep(1)
    pyautogui.click(pyautogui.center(pos_sortie_salle))
    interruptible_sleep(3)

    # SALLE 3
    move(key="d", duration=3.5, sleep_before=0, sleep_after=0.2)

    fight_duration = 20
    end_time = perf_counter() + fight_duration
    while perf_counter() < end_time:
        fight_intensive()

    try:
        pos_sortie_salle = pyautogui.locateOnScreen(BASE_IMAGE_PATH + "sortie_salle_3_dc.png", confidence=0.9, grayscale=True)
    except pyautogui.ImageNotFoundException:
        pos_sortie_salle = None
    
    pyautogui.click(pyautogui.center(pos_sortie_salle))
    interruptible_sleep(3)

    # SALLE 4
    move(key="d", duration=3.5, sleep_before=0, sleep_after=0.2)

    pos_sortie_salle = None
    while not pos_sortie_salle:
        try:
            pos_sortie_salle = pyautogui.locateOnScreen(BASE_IMAGE_PATH + "sortie_salle_4_dc.png", confidence=0.95, grayscale=True)
        except pyautogui.ImageNotFoundException:
            pos_sortie_salle = None
        if not pos_sortie_salle:
            fight_intensive()

    interruptible_sleep(1)
    pyautogui.click(pyautogui.center(pos_sortie_salle))
    interruptible_sleep(3)

    

    # SALLE 5 (BOSS)
    move(key="d", duration=2.2, sleep_before=0, sleep_after=0.5)
    
    pos_sortie_salle = None
    while not pos_sortie_salle:
        try:
            pos_sortie_salle = pyautogui.locateOnScreen(BASE_IMAGE_PATH + "coffre_salle_5_dc.png", confidence=0.8, grayscale=True)
        except pyautogui.ImageNotFoundException:
            pos_sortie_salle = None
        if not pos_sortie_salle:
            fight_intensive()

    interruptible_sleep(1)
    pyautogui.click(pyautogui.center(pos_sortie_salle))
    interruptible_sleep(2)
    pyautogui.click(x=956, y=692)

    move(key="q", duration=1, sleep_before=3, sleep_after=0)
    move(key="d", duration=1.5, sleep_before=0.5, sleep_after=1)
    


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
    # main_for_peche_amakna()
    main_for_dj_dc()

    # BASIC COLLECT
    # collect()


main()
# SCRIPT EXECUTION
# COMMAND: python -m src.main


