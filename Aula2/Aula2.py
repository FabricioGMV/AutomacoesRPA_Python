import os
import pyautogui

arquivo = "C:\\Users\\fabri\\Downloads\\PecasEPerifericos.xlsx"

if os.path.exists(arquivo):
    pyautogui.alert("Arquivo Encontrado!!")
else:
    pyautogui.alert("Arquivo não encontrado!")