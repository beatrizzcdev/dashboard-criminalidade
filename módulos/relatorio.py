# ============================================================
# MODULO 5 - RELATORIO ESTATISTICO
# Trabalho de Estrutura de Dados
# Professor : Joao Otavio Bandeira Diniz
# Analise e Desenvolvimento de Sistemas.
# ============================================================



def calcular_soma(dados):
    soma = 0
    for registro in dados:
        soma += registro["valor"]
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
        if registro["valor"] > maior["valor"]:
            maior = registro
    return maior


def encontrar_menor(dados):
    if len(dados) == 0:
        return None
    menor = dados[0]
    for registro in dados:
        if registro["valor"] < menor["valor"]:
            menor = registro
    return menor


def contar_por_regiao(dados):
    frequencia = {}
    for registro in dados:
        regiao = registro["regiao_id"]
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
            if decrescente and ordenados[j]["valor"] > ordenados[i]["valor"]:
                trocar = True
            elif not decrescente and ordenados[j]["valor"] < ordenados[i]["valor"]:
                trocar = True

            if trocar:
                ordenados[i], ordenados[j] = ordenados[j], ordenados[i]

    return ordenados


def calcular_total_por_ano(dados):
    totais = {}
    for registro in dados:
        ano = str(registro["periodo"])[:4]
        if ano in totais:
            totais[ano] += registro["valor"]
        else:
            totais[ano] = registro["valor"]
    return totais


def formatar_registro(registro):
    return ("Periodo: " + str(registro["periodo"])[:10]
            + " | Regiao ID: " + str(registro["regiao_id"])
            + " | Valor: " + str(registro["valor"]))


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
    linhas.append("Maior valor: " + str(maior["valor"]))
    linhas.append("Menor valor: " + str(menor["valor"]))
    linhas.append("Registro do maior valor: " + formatar_registro(maior))
    linhas.append("Registro do menor valor: " + formatar_registro(menor))

    linhas.append("2. DISTRIBUICAO POR REGIAO")
    frequencia = contar_por_regiao(dados)
    percentuais = calcular_percentuais(frequencia, total_registros)
    regioes = sorted(frequencia.keys())

    for regiao in regioes:
        linhas.append("Regiao ID " + str(regiao) + ": "
                      + str(frequencia[regiao]) + " registros ("
                      + format(percentuais[regiao], ".2f") + "%)")

    linhas.append("3. DEZ MAIORES VALORES")
    maiores = ordenar_registros(dados, True)
    limite = min(10, len(maiores))
    for i in range(limite):
        linhas.append(str(i + 1) + ". " + formatar_registro(maiores[i]))

    linhas.append("4. DEZ MENORES VALORES")
    menores = ordenar_registros(dados, False)
    limite = min(10, len(menores))
    for i in range(limite):
        linhas.append(str(i + 1) + ". " + formatar_registro(menores[i]))

    linhas.append("5. EVOLUCAO ANUAL")
    totais_anuais = calcular_total_por_ano(dados)
    anos = sorted(totais_anuais.keys())
    for ano in anos:
        linhas.append(ano + ": " + str(totais_anuais[ano]))

    linhas.append("6. INSIGHTS DOS DADOS")
    linhas.append("O conjunto possui " + str(total_registros) + " registros.")
    linhas.append("A media dos valores registrados e " + format(media, ".2f") + ".")
    linhas.append("O maior registro foi de " + str(maior["valor"])
                  + ", na regiao " + str(maior["regiao_id"])
                  + ", em " + str(maior["periodo"])[:4] + ".")
    linhas.append("O menor registro foi de " + str(menor["valor"])
                  + ", na regiao " + str(menor["regiao_id"])
                  + ", em " + str(menor["periodo"])[:4] + ".")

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

    linhas.append("Observacao: a soma anual agrega os valores de todas as regioes")
    linhas.append("presentes no arquivo para cada ano. A interpretacao depende")
    linhas.append("da unidade e da metodologia da fonte original dos dados.")
    linhas.append("====================================================")

    return "\n".join(linhas)


def obter_nome_base(caminho):
    # essa funçao eh só pra tirar a pasta e a extensao: "dados/Suicidios.csv" -> "Suicidios"
    nome = caminho.replace("\\", "/").split("/")[-1]
    if nome.lower().endswith(".csv"):
        nome = nome[:-4]
    return nome


def gerar_arquivo_relatorio(caminho, dados):
    if dados is None or len(dados) == 0:
        print("Nao existem dados carregados para gerar o relatorio.")
        return

    nome_base = obter_nome_base(caminho)
    conteudo = montar_relatorio(nome_base, dados)
    nome_saida = "relatorio_" + nome_base + ".txt"

    arquivo = open(nome_saida, "w", encoding="utf-8")
    arquivo.write(conteudo)
    arquivo.close()

    print("Relatorio gerado com sucesso: " + nome_saida)
    print("Quantidade de registros analisados:", len(dados))


def menu_relatorio(datasets):
    caminhos = list(datasets.keys())

    while True:
        print("===== MODULO 5 - RELATORIOS =====")
        for i in range(len(caminhos)):
            print(str(i + 1) + " - " + obter_nome_base(caminhos[i]))
        print(str(len(caminhos) + 1) + " - Gerar todos os relatorios")
        print("0 - Sair")

        opcao = input("Escolha uma opcao: ")

        if opcao.isdigit() and 1 <= int(opcao) <= len(caminhos):
            caminho = caminhos[int(opcao) - 1]
            gerar_arquivo_relatorio(caminho, datasets[caminho])

        elif opcao == str(len(caminhos) + 1):
            for caminho in caminhos:
                gerar_arquivo_relatorio(caminho, datasets[caminho])

        elif opcao == "0":
            print("Modulo de relatorios encerrado.")
            break

        else:
            print("Opcao invalida. Tente novamente.")