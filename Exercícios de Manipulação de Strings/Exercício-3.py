
with open("texto.txt", "r") as f:
    conteudo = f.read()


novo_conteudo = conteudo.replace(" ", "_")


with open("texto_modificado.txt", "w") as f:
    f.write(novo_conteudo)

print("Arquivo modificado salvo como texto_modificado.txt!")