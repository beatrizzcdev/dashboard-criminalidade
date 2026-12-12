# ============================================================
# MODULO 5 - RELATORIO ESTATISTICO
# Trabalho de Estrutura de Dados
# Professor : Joao Otavio Bandeira Diniz
# Analise e Desenvolvimento de Sistemas.
# ============================================================



ARQUIVOS = {
    "1": {
        "nome": "Homicidios de mulheres",
        "arquivo": "Homicidios_Mulheres_paises_regioes_regioes_dados.csv"
    },
    "2": {
        "nome": "Homicidios de jovens",
        "arquivo": "Homicidios_de_Jovens_paises_regioes_regioes_dados.csv"
    },
    "3": {
        "nome": "Obitos por armas de fogo",
        "arquivo": "Obitos_por_Armas_de_Fogo_paises_regioes_regioes_dados.csv"
    },
    "4": {
        "nome": "Suicidios",
        "arquivo": "Suicidios_paises_regioes_estados_regioes_dados.csv"
    }
}


def importar_dados(caminho):
    
    dados = []

    try:
        arquivo = open(caminho, "r", encoding="utf-8-sig")
        linhas = arquivo.readlines()
        arquivo.close()
    except FileNotFoundError:
        print("Arquivo nao encontrado:", caminho)
        return dados

    if len(linhas) == 0:
        return dados

    cabecalho = linhas[0].strip().split(",")

    for linha in linhas[1:]:
        linha = linha.strip()
        if linha == "":
            continue

        valores = linha.split(",")
        if len(valores) != len(cabecalho):
            continue

        registro = {}
        for i in range(len(cabecalho)):
            registro[cabecalho[i].strip()] = valores[i].strip()

        try:
            registro["Valor"] = float(registro["Valor"])
            dados.append(registro)
        except (ValueError, KeyError):
            continue

    return dados


def calcular_soma(dados):
    soma = 0
    for registro in dados:
        soma += registro["Valor"]
    return soma


def calcular_media(dados):
    if len(dados) == 0:
        return 0
    return calcular_soma(dados) / len(dados)


def encontrar_maior(dados):
    if len(dados) == 0:
        return None
    maior = dados[0]
    for registro in dados:
        if registro["Valor"] > maior["Valor"]:
            maior = registro
    return maior


def encontrar_menor(dados):
    if len(dados) == 0:
        return None
    menor = dados[0]
    for registro in dados:
        if registro["Valor"] < menor["Valor"]:
            menor = registro
    return menor


def contar_por_regiao(dados):
    frequencia = {}
    for registro in dados:
        regiao = registro["Região ID"]
        if regiao in frequencia:
            frequencia[regiao] += 1
        else:
            frequencia[regiao] = 1
    return frequencia


def calcular_percentuais(frequencia, total):
    percentuais = {}
    if total == 0:
        return percentuais

    for regiao in frequencia:
        percentuais[regiao] = (frequencia[regiao] / total) * 100
    return percentuais


def ordenar_registros(dados, decrescente=False):
    ordenados = dados.copy()

    # ordenacao por comparacao
    for i in range(len(ordenados)):
        for j in range(i + 1, len(ordenados)):
            trocar = False
            if decrescente and ordenados[j]["Valor"] > ordenados[i]["Valor"]:
                trocar = True
            elif not decrescente and ordenados[j]["Valor"] < ordenados[i]["Valor"]:
                trocar = True

            if trocar:
                ordenados[i], ordenados[j] = ordenados[j], ordenados[i]

    return ordenados


def calcular_total_por_ano(dados):
    totais = {}
    for registro in dados:
        ano = registro["Período"][:4]
        if ano in totais:
            totais[ano] += registro["Valor"]
        else:
            totais[ano] = registro["Valor"]
    return totais


def formatar_registro(registro):
    return ("Periodo: " + registro["Período"][:10]
            + " | Regiao ID: " + registro["Região ID"]
            + " | Valor: " + str(registro["Valor"]))


def montar_relatorio(nome_dataset, dados):
    linhas = []
    linhas.append("====================================================")
    linhas.append("          RELATORIO ESTATISTICO DE DADOS")
    linhas.append("====================================================")
    linhas.append("Base analisada: " + nome_dataset)
    linhas.append("Trabalho: Estrutura de Dados")
    linhas.append("----------------------------------------------------")

    if len(dados) == 0:
        linhas.append("Nao existem registros validos para esta base.")
        return "\n".join(linhas)

    total_registros = len(dados)
    soma = calcular_soma(dados)
    media = calcular_media(dados)
    maior = encontrar_maior(dados)
    menor = encontrar_menor(dados)

    linhas.append("1. ESTATISTICAS GERAIS")
    linhas.append("Quantidade de registros: " + str(total_registros))
    linhas.append("Soma dos valores: " + str(soma))
    linhas.append("Media dos valores: " + format(media, ".2f"))
    linhas.append("Maior valor: " + str(maior["Valor"]))
    linhas.append("Menor valor: " + str(menor["Valor"]))
    linhas.append("Registro do maior valor: " + formatar_registro(maior))
    linhas.append("Registro do menor valor: " + formatar_registro(menor))

    linhas.append("\n2. DISTRIBUICAO POR REGIAO")
    frequencia = contar_por_regiao(dados)
    percentuais = calcular_percentuais(frequencia, total_registros)
    regioes = sorted(frequencia.keys())

    for regiao in regioes:
        linhas.append("Regiao ID " + regiao + ": "
                      + str(frequencia[regiao]) + " registros ("
                      + format(percentuais[regiao], ".2f") + "%)")

    linhas.append("\n3. DEZ MAIORES VALORES")
    maiores = ordenar_registros(dados, True)
    limite = min(10, len(maiores))
    for i in range(limite):
        linhas.append(str(i + 1) + ". " + formatar_registro(maiores[i]))

    linhas.append("\n4. DEZ MENORES VALORES")
    menores = ordenar_registros(dados, False)
    limite = min(10, len(menores))
    for i in range(limite):
        linhas.append(str(i + 1) + ". " + formatar_registro(menores[i]))

    linhas.append("\n5. EVOLUCAO ANUAL")
    totais_anuais = calcular_total_por_ano(dados)
    anos = sorted(totais_anuais.keys())
    for ano in anos:
        linhas.append(ano + ": " + str(totais_anuais[ano]))

    linhas.append("\n6. INSIGHTS DOS DADOS")
    linhas.append("O conjunto possui " + str(total_registros) + " registros.")
    linhas.append("A media dos valores registrados e " + format(media, ".2f") + ".")
    linhas.append("O maior registro foi de " + str(maior["Valor"])
                  + ", na regiao " + maior["Região ID"]
                  + ", em " + maior["Período"][:4] + ".")
    linhas.append("O menor registro foi de " + str(menor["Valor"])
                  + ", na regiao " + menor["Região ID"]
                  + ", em " + menor["Período"][:4] + ".")

    if len(anos) > 0:
        ano_maior_total = anos[0]
        ano_menor_total = anos[0]
        for ano in anos:
            if totais_anuais[ano] > totais_anuais[ano_maior_total]:
                ano_maior_total = ano
            if totais_anuais[ano] < totais_anuais[ano_menor_total]:
                ano_menor_total = ano

        linhas.append("O ano com maior soma de valores foi " + ano_maior_total
                      + ", com " + str(totais_anuais[ano_maior_total]) + ".")
        linhas.append("O ano com menor soma de valores foi " + ano_menor_total
                      + ", com " + str(totais_anuais[ano_menor_total]) + ".")

    linhas.append("\nObservacao: a soma anual agrega os valores de todas as regioes")
    linhas.append("presentes no arquivo para cada ano. A interpretacao depende")
    linhas.append("da unidade e da metodologia da fonte original dos dados.")
    linhas.append("====================================================")

    return "\n".join(linhas)


def gerar_arquivo_relatorio(chave):
    informacoes = ARQUIVOS[chave]
    dados = importar_dados(informacoes["arquivo"])

    if len(dados) == 0:
        print("Nao foi possivel gerar o relatorio.")
        return

    conteudo = montar_relatorio(informacoes["nome"], dados)
    nome_saida = "relatorio_" + chave + ".txt"

    arquivo = open(nome_saida, "w", encoding="utf-8")
    arquivo.write(conteudo)
    arquivo.close()

    print("Relatorio gerado com sucesso: " + nome_saida)
    print("Quantidade de registros analisados:", len(dados))


def menu_relatorio():
    while True:
        print("\n===== MODULO 5 - RELATORIOS =====")
        print("1 - Homicidios de mulheres")
        print("2 - Homicidios de jovens")
        print("3 - Obitos por armas de fogo")
        print("4 - Suicidios")
        print("5 - Gerar todos os relatorios")
        print("0 - Sair")

        opcao = input("Escolha uma opcao: ")

        if opcao in ARQUIVOS:
            gerar_arquivo_relatorio(opcao)
        elif opcao == "5":
            for chave in ARQUIVOS:
                gerar_arquivo_relatorio(chave)
        elif opcao == "0":
            print("Modulo de relatorios encerrado.")
            break
        else:
            print("Opcao invalida. Tente novamente.")


# executa o menu quando este arquivo e iniciado diretamente.
if __name__ == "__main__":
    menu_relatorio()
