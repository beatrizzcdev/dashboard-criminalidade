def armazenar_dados(linhas):
    registros = []

    for i in range(len(linhas)):
        if i == 0:
            continue

        linha = linhas[i]
        dados = linha.strip().split(",")

        registro = {
            "periodo": dados[0][0:4],
            "regiao_id": int(dados[1]),
            "valor": int(dados[2])
        }

        registros.append(registro)

    return registros