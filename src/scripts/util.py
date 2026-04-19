import time
import pyautogui as pag
import pynput as pq
from queue import Queue

area_queue = Queue()

def select_area():
    """
    Allows the user to select an area that they would like to use for screenshotting.
    This is not required however it will make computation faster.
    :return:
    """
    print("keybind pressed")
    box_corners = [
        (int, int),
        (int, int)
    ]
    count = 0
    active = True
    while active:
        with pq.mouse.Events() as events:
            event = events.get(0.5)
            if type(event) != pq.mouse.Events.Click: continue
            if event.button == pq.mouse.Button.left and count <= 1:
                box_corners[count] = (event.x, event.y)
                count += 1
            if count > 1: break
        time.sleep(0.1)
    pag.screenshot("src/img/logo.png", region=box_corners[0] + box_corners[1])

def area_search(img_url, search_area, confidence=0.5):
    """
    Searches for the first instance of the provided image in the provided search area.
    :param img_url:
    :param search_area:
    :param confidence:
    :return:
    """
    try:
        look = pag.locateOnScreen(
            image=img_url,
            confidence=confidence,
            region=search_area
        )
        if look:
            pass
    except pag.ImageNotFoundException: pass