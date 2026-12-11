import keyboard
import pyautogui
from time import perf_counter

from system import interruptible_sleep

SKILLS = [{"name":"Pied du sacrieur", "key":(701, 968), "preparation": 0.25, "cooldown": 1, "priority": 1},
          {"name":"Corp à corps", "key":(1215, 968), "preparation": 0.25, "cooldown": 4, "priority": 4},
          {"name":"Epée volante", "key": "é", "preparation": 0.3, "cooldown": 21.7, "priority": 3},
          {"name":"Attirance", "key":"&", "preparation": 0.35, "cooldown": 6.1, "priority": 2},
          {"name":"Afflux", "key":(1082, 968), "preparation": 0.4, "cooldown": 8.7, "priority": 5},
          {"name":"Punition", "key":(1148, 968), "preparation": 0.5, "cooldown": 13, "priority": 6}]

def move(key: str, duration: float, sleep_before: float = 0.2, sleep_after: float = 0.2) -> None:
    """Move with key for duration"""
    interruptible_sleep(sleep_before)
    keyboard.press(key)
    interruptible_sleep(duration)
    keyboard.release(key)
    interruptible_sleep(sleep_after)

def collect() -> None:
    keyboard.press_and_release('e')
    interruptible_sleep(4)

def defend_wait(time: int) -> None:
    time_wait = 0
    while time_wait < time:
        time_wait += 7
        interruptible_sleep(7)
        keyboard.press_and_release("&")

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


def advanced_fight(skills: list[dict[str,any]], lag: float=0.1) -> list[dict[str,any]]:
    """Allows to fight with selected skills and with a perfect timing"""

    now = perf_counter()

    # INFO: If one of skill is still loading (preparation)
    if any(skill.get("exec_time") and (skill["exec_time"] + skill["preparation"] > now)
           for skill in skills):
        return skills

    def get_next_skill_priority(skill: dict[str, any]) -> tuple:
        if not skill.get("exec_time"): # skill never executed
            return (False, 0, skill["priority"])
        ready_time = (skill.get("exec_time") + skill["cooldown"] + skill["preparation"]) # skill ready time
        return (True, ready_time, skill["priority"])

    next_skill = min(skills, key=get_next_skill_priority)

    skill_never_exec = (not next_skill.get("exec_time"))
    skill_ready = (next_skill.get("exec_end_time", 0) + lag < now)
    # INFO: If the attack never executed OR If the attack ready
    if skill_never_exec or skill_ready:
        key = next_skill["key"]
        if len(key)==1:
            keyboard.press_and_release(key)
        else:
            pyautogui.click(x=key[0], y=key[1])
        next_skill["exec_time"] = now
        next_skill["exec_end_time"] = next_skill["exec_time"] + next_skill["cooldown"] + next_skill["preparation"]

    return skills

def combot_fight(skills: list[dict[str,any]], lag: float=0.0) -> list[dict[str,any]]:
    skills = advanced_fight(skills=skills, lag=lag)
    interruptible_sleep(0.2)
    skills = advanced_fight(skills=skills, lag=lag)
    interruptible_sleep(0.2)
    skills = advanced_fight(skills=skills, lag=lag)
    interruptible_sleep(0.2)
    skills = advanced_fight(skills=skills, lag=lag)
    interruptible_sleep(0.2)
    skills = advanced_fight(skills=skills, lag=lag)
    interruptible_sleep(0.2)
    skills = advanced_fight(skills=skills, lag=lag)
    return skills