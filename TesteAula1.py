import pyautogui
import time

#Pausa de 2s entre os comandos
pyautogui.PAUSE = 2

#Abra o menu inicial
pyautogui.press("win")

#Pesquisa o bloco de notas no menu e abre
pyautogui.write("Bloco de Notas", interval=0.2)
pyautogui.press("enter")

#Aguarda 2s para termiar de abrir o bloco de notas
time.sleep(1)

#Digita o texto no bloco de notas
pyautogui.write("Automacao com Python usando o PyAutoGui", interval=0.1)

#Salvando com o CTRL+S
pyautogui.hotkey("CTRL", "S")

#Pausa para selecionar o local de salvar
time.sleep(2)

#Escreve o nome do arquivo
pyautogui.write("TesteAula1_RDA")
pyautogui.press("Enter")

#Fecha o bloco de notas
pyautogui.hotkey("Alt", "F4")

print("Automação Concluída!!")