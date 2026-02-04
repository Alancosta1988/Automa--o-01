#0. mostrava posição atual do mouse 
#1. selecionar o arquivo na area de trabalho 
#2. copiar o arquivo
#3. abre o navegador 
#4. maximixar janela
#5. digitar "gmail.com" na barra de endereço
#6. clicar em "novo email" na aba de endereço 
#7. digitar o destinatario
#8. digitar o assunto
#9. cola o arquivo
#10. enviar o email.

import pyautogui
import time

#0. mostrava posição atual do mouse
time.sleep(6)

posicao=pyautogui.position()
print(" posição atual do mouse :", posicao)


#1. selecionar o arquivo na area de trabalho 
time.sleep(6)

pyautogui.moveTo(x=332, y=174, duration=1)
time.sleep(1)
pyautogui.click()
time.sleep(1)

#2. copiar o arquivo
pyautogui.hotkey('ctrl','c')
time.sleep(1)

#3. abre o navegador 
pyautogui.moveTo(x=51, y=769, duration=1)
time.sleep(1)
pyautogui.doubleClick()
time.sleep(3)

#4. maximixar janela
pyautogui.hotkey('win', 'up')
time.sleep(2)

#5. digitar "gmail.com" na barra de endereço
pyautogui.hotkey('ctrl', 'l')
time.sleep(1)
pyautogui.typewrite("gmail.com", interval=0.1)
time.sleep(1)
pyautogui.press('enter')
time.sleep(6)

#6. clicar em "novo email" na aba de endereço
pyautogui.moveTo(x=91, y=271, duration=1)
pyautogui.click()
time.sleep(2)

#7. digitar o destinatario
pyautogui.typewrite("alanvigilancia2017@gmail.com", interval=0.1)
time.sleep(1)
pyautogui.press('enter')
time.sleep(1)
pyautogui.press('tab')
time.sleep(1)

#8. digitar o assunto
pyautogui.typewrite("documento", interval=0.1)
time.sleep(1)
pyautogui.press('tab')
time.sleep(1)

#9. cola o arquivo
pyautogui.hotkey('ctrl', 'v')
time.sleep(5)

#10. enviar o email.
pyautogui.moveTo(x=1243, y=976, duration=1)
time.sleep(2)
pyautogui.click()











