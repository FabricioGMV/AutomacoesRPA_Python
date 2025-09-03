import pyautogui
import time

#1º: Definir área do click
area_x1, area_y1 = 500, 300 #canto superior esquerdo
area_x2, area_y2 = 600, 400 #Canto inferior direito

print("Mova o cursor para ativar o clique automático")

while True:
    x, y = pyautogui.position() #Posição do mouse

    #Verifica se o cursos está dentro da área especificada
    if area_x1 <= x <= area_x2 and area_y1 <= y <= area_y2:
        pyautogui.click(x, y) #Click na posição do cursor
        print(f"Clicado em: X= {x}, Y= {y}")
        time.sleep(2)
    else:
        print(f"Clicado fora da área especificada: X= {x}, Y= {y}")

    time.sleep(1)