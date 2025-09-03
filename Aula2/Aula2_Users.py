import pyautogui

try:
    usuario = pyautogui.password("Informe a senha: ")
    if usuario == "7!Qx^2Z@dF%9k&P3w*4$VmN+6h#Gt?8y=Jr":
        pyautogui.alert("Seja bem vindo Diretor!!", "Boas vindas")
    else:
        pyautogui.alert("Acesso negado!!", "Senha errada!")

except Exception as e:
    pyautogui.alert("ERRO: ", e)