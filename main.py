import pyautogui as pag
import time
import threading
import pynput as pq

import src.scripts.util as util

RUNNING = True
SEARCH_AREA = (0, 0, pag.size()[0], pag.size()[1])

def on_activate():
    """Runs targeted area search function for the area selection hotkey."""
    threading.Thread(target=util.select_area, daemon=True).start()

AREA_SELECT_HOTKEY = pq.keyboard.HotKey(
    pq.keyboard.HotKey.parse("<ctrl>+;"),
    on_activate
)

#This is to convert the keycodes into more standard ones, i.e. left shift and right shift are merged
def for_canonical(func): return lambda x: func(listener.canonical(x))

#Listener for the area selection hotkey
listener = pq.keyboard.Listener(
    on_press=for_canonical(AREA_SELECT_HOTKEY.press),
    on_release=for_canonical(AREA_SELECT_HOTKEY.release)
)
listener.start()


# Main loop
while RUNNING:
    if not util.area_queue.empty():
        area = util.area_queue.get()
        SEARCH_AREA = area[0] + area[1]
        print(SEARCH_AREA)

    if None not in SEARCH_AREA:
        threading.Thread(target=util.area_search("src/img/logo.png", SEARCH_AREA, 0.8), daemon=True).start()

    time.sleep(0.1)