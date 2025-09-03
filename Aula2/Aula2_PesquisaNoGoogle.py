import pyautogui
import time

def ActionAbrirNavegador():
    pyautogui.press('win')
    time.sleep(1)

    pyautogui.write("Google")
    time.sleep(1)

    pyautogui.press('enter')
    time.sleep(1)

def ActionAbrirNovaGuia():
    pyautogui.hotkey('ctrl', 't')
    time.sleep(1)

def ActionPesquisar(termo):
    pyautogui.write('https://chatgpt.com/?model=auto')
    pyautogui.press('enter')
    time.sleep(2)

    pyautogui.write(termo)
    pyautogui.press('enter')

ActionAbrirNavegador()
ActionAbrirNovaGuia()
ActionPesquisar("PyAutoGUI")
