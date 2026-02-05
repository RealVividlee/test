import random
import time

import pyautogui

QWERTY_LETTERS = "qwertyuiopasdfghjklzxcvbnm"
LETTER_COUNT = 3
MAX_UP = 3
MAX_DOWN = 4
KEY_DELAY_S = 0.15
POST_SEARCH_DELAY_RANGE_S = (5.32, 7.54)


def press_with_delay(key: str, repeats: int = 1) -> None:
    for _ in range(repeats):
        pyautogui.press(key)
        time.sleep(KEY_DELAY_S)


def main() -> None:
    for _ in range(30):
        pyautogui.hotkey("ctrl", "t")
        time.sleep(KEY_DELAY_S)

        letters = "".join(random.choice(QWERTY_LETTERS) for _ in range(LETTER_COUNT))
        pyautogui.typewrite(letters, interval=KEY_DELAY_S)

        up_presses = random.randint(0, MAX_UP)
        down_presses = random.randint(0, MAX_DOWN)

        press_with_delay("up", up_presses)
        press_with_delay("down", down_presses)

        pyautogui.press("enter")

        delay = random.uniform(*POST_SEARCH_DELAY_RANGE_S)
        time.sleep(delay)

        pyautogui.hotkey("ctrl", "w")
        time.sleep(KEY_DELAY_S)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        pass
