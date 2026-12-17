from time import perf_counter
import keyboard

from system import interruptible_wait_until

def execute_move(move: dict[str, any]) -> None:
    """
    Execute a move recorded by get_zqsde_move.

    Args:
        move (dict): The move to execute.
    """
    start_time = perf_counter()

    for event in move["events"]:

        target_time = start_time + event["time"]

        if not interruptible_wait_until(target_time):
            return
        
        if event["event"] == "down":
            keyboard.press(event["key"])
        elif event["event"] == "up":
            keyboard.release(event["key"])
