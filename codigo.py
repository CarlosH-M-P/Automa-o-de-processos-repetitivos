import pyautogui
import time
import pandas

pyautogui.PAUSE = 0.5


# Abrir o navegador e pagina desejada

pyautogui.press("Win")
pyautogui.write("Edge")
pyautogui.press("Enter")
link = "https://dlp.hashtagtreinamentos.com/python/intensivao/login"
pyautogui.write(link)
pyautogui.press("Enter")
time.sleep(3.5)

# Fazer o login

pyautogui.click(x=885, y=462)
pyautogui.write("CarlosDev@outlook.com")
pyautogui.press("Tab")
pyautogui.write("ProgramandoAuto")
pyautogui.press("Tab")
pyautogui.press("Enter")
time.sleep(4)

# Cadastrar os produtos puxando da database

tabela = pandas.read_csv("produtos.csv")

for linha in tabela.index:
        

    pyautogui.click(x=844, y=315)
        # Codigo do produto

    codigo = tabela.loc[linha, "codigo"]
    pyautogui.write("MOLO000251")
    pyautogui.press("Tab")

        # Marca do produto
    marca = tabela.loc[linha, "marca"]
    pyautogui.write("Logitech")
    pyautogui.press("Tab")

    # Tipo do produto
    tipo = tabela.loc[linha, "tipo"]
    pyautogui.write("Mouse")
    pyautogui.press("Tab")

    # Categoria do produto
    categoria = str(tabela.loc[linha, "categoria"])
    pyautogui.write(categoria)
    pyautogui.press("Tab")

    # Preco do produto
    preco = str(tabela.loc[linha, "preco_unitario"])
    pyautogui.write(preco)
    pyautogui.press("Tab")

    # Custo do produto
    custo = str(tabela.loc[linha, "custo"])
    pyautogui.write(custo)
    pyautogui.press("Tab")

    # Obs do produto
    obs = str(tabela.loc[linha, "obs"])
   
    if obs != "nan":
        pyautogui.write(obs)

    pyautogui.press("Tab")
    pyautogui.press("Enter")

    # Voltar pro início da tela
    pyautogui.scroll(5000)