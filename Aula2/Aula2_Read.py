import os
import pyautogui

try:
    arquivo = open("C:\\Users\\fabri\\OneDrive\\Documentos\\Faculdade\\RPA\\Aula2\\dados.txt", "r")

    conteudo = arquivo.read()
    print(conteudo)

except FileNotFoundError:
    pyautogui.alert("Arquivo não encontrado!")

finally:
    print("Encerrando a operação...")