
with open("texto.txt", "r") as f:
    texto = f.read()


palavras = texto.split()  

quantidade = len(palavras)


print(f"O texto possui {quantidade} palavras.")