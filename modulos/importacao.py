def importar_csv(caminho):
    arquivo = open(caminho, "r", encoding="utf-8-sig")

    linhas = arquivo.readlines()
    arquivo.close()

    return linhas 