import pyautogui as pag

screenWidth, screenHeight = pag.size()

img = pag.screenshot('fah.png')

try:
    print(pag.locateOnScreen('test.png', confidence=0.8))
except pag.ImageNotFoundException:
    print('No image')