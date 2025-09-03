import os
import pyautogui

try:
    numero = float(input("Digite um número: "))
    div = 10/numero

    pyautogui.alert(f"O resultado da divisão é: {div:.0f}", "Resultado da conta")

except ZeroDivisionError:
    #Tratamento de excessão por zero.
    print("ERRO: Não é possível realizar uma divisão por zero.")

except ValueError:
    #Tratamento de excessão de conversão de tipo float para String.
    print("ERRO: o valor digitado foi string e não numérico.")
except Exception as e:
    #Tratamento qualquer tipo de erro não tratado antes.
    print("Ocorreu um erro inesperado: ", e)

#Sempre é executado no final do fluxo
finally:
    print("Finalizando a operação...")