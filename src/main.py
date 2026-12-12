""" Main entry point for the game bot """

import keyboard
import pyautogui
from time import perf_counter
import winsound

from system import launch_loop, interruptible_sleep, STOP_EVENT
from listener import get_zqsde_move
from execution import execute_move, execute_inverse_move
from helpers import load_json
from actions import fight_stationary, fight_attirance, move, fight_intensive, combot_fight, SKILLS
from vision import peche, detect_salle, detect_chat_message
from pos_and_click import go_to_fleur, find_image
from services.logger import logger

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

def main_for_cereales():
    """
    Se rendre champs des ingalsses au zaap
    """
    move_c2 = load_json("zqsde_move_cereales_2.json")
    execute_move(move=move_c2)
    interruptible_sleep(7)
    
    move_c1 = load_json("zqsde_move_cereales_1.json")
    execute_move(move=move_c1)
    interruptible_sleep(7)


def main_for_peche_amakna():
    """
    Se rendre en 9,18 et aller dans le renfoncement de l'étang
    """
    TENTA_PECHE = 2
    fight_stationary()
    go_to_fleur()

    # COIN PECHE 1 (haut)
    move(key="z", duration=0.3, sleep_before=2, sleep_after=0)
    fight_stationary()

    list_is_fish = [peche()]
    while any(list_is_fish[-TENTA_PECHE:]):
        list_is_fish.append(peche())
        fight_attirance()

    fight_stationary()
    go_to_fleur()

    # COIN PECHE 2 (bas)
    move(key="s", duration=2, sleep_before=1, sleep_after=0)
    fight_stationary()

    list_is_fish = [peche()]
    while any(list_is_fish[-TENTA_PECHE:]):
        list_is_fish.append(peche())
        fight_attirance()
    
    go_to_fleur()

    # COIN PECHE 3 (droite)
    move(key="d", duration=1.5, sleep_before=1, sleep_after=0)
    fight_stationary()

    list_is_fish = [peche()]
    while any(list_is_fish[-TENTA_PECHE:]):
        list_is_fish.append(peche())
        fight_attirance()

    go_to_fleur()

    # COIN PECHE 4 (bas droite)
    move(key="s", duration=2, sleep_before=2, sleep_after=0)
    move(key="d", duration=1.6, sleep_before=0.5, sleep_after=0)
    fight_stationary()

    list_is_fish = [peche()]
    while any(list_is_fish[-TENTA_PECHE:]):
        list_is_fish.append(peche())
        fight_attirance()


    # COIN PECHE 5 (bas bas droite)
    move(key="s", duration=1.2, sleep_before=2, sleep_after=0)
    move(key="d", duration=1, sleep_before=0.5, sleep_after=0)
    fight_stationary()

    list_is_fish = [peche()]
    while any(list_is_fish[-TENTA_PECHE:]):
        list_is_fish.append(peche())
        fight_attirance()

    
    move(key="q", duration=1, sleep_before=2, sleep_after=0)
    move(key="z", duration=1.2, sleep_before=0.5, sleep_after=0)
    fight_stationary()
    move(key="q", duration=3, sleep_before=1, sleep_after=1)
    # defend_wait(30)


def main_for_dj_dc():
    # global SKILLS

    # ENTREE

    # pos_entrer = find_image(image_name="bouton_entrer_dc.png", confidence=0.8, region=(1191, 714, 294, 144))
    # if pos_entrer:
    #     pyautogui.click(pyautogui.center(pos_entrer))
    #     logger.info("Click bouton entrer")


    # SALLE 1
    logger.info("SALLE 1")
    move(key="d", duration=2.5, sleep_before=2, sleep_after=0.2)

    pos_sortie_salle = None
    while not pos_sortie_salle and not STOP_EVENT.is_set():
        pos_sortie_salle = find_image(image_name="sortie_salle_1_dc.png", confidence=0.95)
        if not pos_sortie_salle:
            fight_intensive()
            move(key="z", duration=0.1, sleep_before=0, sleep_after=0.1)
    interruptible_sleep(1)
    pyautogui.click(pyautogui.center(pos_sortie_salle))


    # SALLE 2
    logger.info("SALLE 2")
    move(key="d", duration=2.5, sleep_before=3, sleep_after=0.2)
    
    pos_sortie_salle = None
    while not pos_sortie_salle and not STOP_EVENT.is_set():
        pos_sortie_salle = find_image(image_name="sortie_salle_2_dc.png", confidence=0.95)
        if not pos_sortie_salle:
            fight_intensive()
            move(key="z", duration=0.2, sleep_before=0, sleep_after=0.1)

    interruptible_sleep(1)
    pyautogui.click(pyautogui.center(pos_sortie_salle))


    # SALLE 3
    logger.info("SALLE 3")
    move(key="d", duration=3.5, sleep_before=3, sleep_after=0.2)


    while not detect_salle(wanted_number="3") and not STOP_EVENT.is_set():
        fight_intensive()


    pos_sortie_salle = None
    limit = 0
    while not pos_sortie_salle and limit < 5:
        pos_sortie_salle = find_image(image_name="sortie_salle_3_dc.png", confidence=0.85, grayscale=True)
        if not pos_sortie_salle:
            move(key="z", duration=0.2, sleep_before=0.5, sleep_after=0.5)
            logger.info("pos not found")
            limit += 1
        
    pyautogui.click(pyautogui.center(pos_sortie_salle))

    # SALLE 4
    logger.info("SALLE 4")
    move(key="s", duration=0.2, sleep_before=3, sleep_after=0.1)
    move(key="d", duration=4, sleep_before=0, sleep_after=0.2)

    pos_sortie_salle = None
    while not pos_sortie_salle and not STOP_EVENT.is_set():
        pos_sortie_salle = find_image(image_name="sortie_salle_4_dc.png", confidence=0.9)
        if not pos_sortie_salle:
            fight_intensive()

    interruptible_sleep(1)
    pyautogui.click(pyautogui.center(pos_sortie_salle))

    
    # SALLE 5 (BOSS)
    logger.info("SALLE 5")
    move(key="d", duration=2.2, sleep_before=4, sleep_after=0.5)
    
    pos_sortie_salle = None
    while not pos_sortie_salle and not STOP_EVENT.is_set():
        pos_sortie_salle = find_image(image_name="coffre_salle_5_dc.png", confidence=0.8)
        if not pos_sortie_salle:
            fight_intensive()
            move(key="q", duration=0.1, sleep_before=0, sleep_after=0)

    interruptible_sleep(1)
    pyautogui.click(pyautogui.center(pos_sortie_salle))
    interruptible_sleep(2)
    # pyautogui.click(x=956, y=692) # Bouton "Récupérer butin"
    # logger.info("Click Récup butin")
    pyautogui.click(x=1200, y=700) # Bouton "Refaire seul"

    # INFO: Make sound if message is detect in chat
    if detect_chat_message(words_to_search=["tekill","bot", "ban", "clicker", "triche", "cheat"]):
        winsound.Beep(1500, 300)
        winsound.Beep(1500, 300)


@launch_loop
def main():



    # main_for_bois_cereales()
    main_for_cereales()
    # main_for_peche_amakna()
    # main_for_dj_dc()
    
    

main()
# SCRIPT EXECUTION
# COMMAND: python -m src.main

