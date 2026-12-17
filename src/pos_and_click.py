import numpy as np
import pyautogui
import keyboard

from system import launch_loop, interruptible_sleep

BASE_IMAGE_PATH = "src/data/screenshots/"

def go_to_fleur() -> bool:
    """
    Find and click on the flower image on the screen. 
    Returns True if found and clicked, False otherwise.
    """
    try:
        pos_fleur = pyautogui.locateOnScreen(
            BASE_IMAGE_PATH + "fleur_verte_peche.png",
            confidence=0.8,
            grayscale=True,
        )
    except pyautogui.ImageNotFoundException:
        pos_fleur = None

    if pos_fleur:
        pyautogui.click(pyautogui.center(pos_fleur))
        interruptible_sleep(1)
        return True
    else :
        interruptible_sleep(1)
        return False

def find_image(image: str | np.ndarray, confidence: float=0.8, grayscale: bool=True, region: tuple[int, int, int, int]|None=None):
    """Find image on screen and return position or None"""
    if isinstance(image, str):
        image = BASE_IMAGE_PATH + image
    try:
        return pyautogui.locateOnScreen(image, 
                                        confidence=confidence, 
                                        grayscale=grayscale, 
                                        region=region)
    except pyautogui.ImageNotFoundException:
        return None

# @launch_loop
# def main():
#     keyboard.wait("a")
#     if go_to_test():
#         print("sortie")
# main()

# python -m src.click_move
# python -m mouseinfo

