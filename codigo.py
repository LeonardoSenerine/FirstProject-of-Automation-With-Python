import pyautogui
import time

import pyperclip
pyautogui.PAUSE = 0.5  # Pausa de 1 segundo entre cada acción

pyautogui.press('win')

pyautogui.write('chrome')

pyautogui.press('enter')

link = 'https://dlp.hashtagtreinamentos.com/python/intensivao/login'

pyautogui.write(link)
pyautogui.press('enter')

time.sleep(2)

pyautogui.click(x=-1196, y=447)
pyautogui.write('pythonimpressionador@gmail.com')



time.sleep(0.2)
pyautogui.press("tab")
pyautogui.write('pythonimpressionador@gmail.com')
pyautogui.press("tab")
pyautogui.write('pythonimpressionador@gmail.com')
time.sleep(0.2)
pyautogui.press("tab")
pyautogui.press("enter")

time.sleep(2)

import pandas 

tabela = pandas.read_csv('produtos.csv')
print(tabela)

for linha in tabela.index:
    pyautogui.click(x=-1301, y=302)
    
    codigo = tabela.loc[linha, "codigo"]
    pyautogui.write(str(codigo))
    pyautogui.press("tab")

    marca = tabela.loc[linha, "marca"]
    pyautogui.write(str(marca))
    pyautogui.press("tab")

    tipo = tabela.loc[linha, "tipo"]
    pyautogui.write(str(tipo))
    pyautogui.press("tab")

    categoria = tabela.loc[linha, "categoria"]
    pyautogui.write(str(categoria))
    pyautogui.press("tab")

    preco_unitario = tabela.loc[linha, "preco_unitario"]
    pyautogui.write(str(preco_unitario))
    pyautogui.press("tab")

    custo = tabela.loc[linha, "custo"]
    pyautogui.write(str(custo))
    pyautogui.press("tab")

    obs = str(tabela.loc[linha, "obs"])
    if obs != "nan":
        pyautogui.write(obs)
  
    pyautogui.write(str(obs))
    pyautogui.press("tab")
    pyautogui.press("enter")
    pyautogui.scroll(5000)







