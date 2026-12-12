
campos = ("Período", "Região ID", "Valor")

historico = []


def buscar_regiao(dados, regiao_id):
    encontrados = []

    for registro in dados:
        if str(registro["Região ID"]) == str(regiao_id):
            encontrados.append(registro)

    historico.append("Busca pela região: " + str(regiao_id))

    return encontrados


def buscar_periodo(dados, ano):
    encontrados = []

    for registro in dados:
        periodo = str(registro["Período"])

        if periodo[:4] == str(ano):
            encontrados.append(registro)

    historico.append("Busca pelo ano: " + str(ano))

    return encontrados


def filtrar_regiao_periodo(dados, regiao_id, ano):
    encontrados = []

    for registro in dados:
        periodo = str(registro["Período"])

        if str(registro["Região ID"]) == str(regiao_id) and periodo[:4] == str(ano):
            encontrados.append(registro)

    historico.append("Filtro por região e ano")

    return encontrados


def ordenar_valores(dados):
    ordenados = dados.copy()

    for i in range(len(ordenados)):
        for j in range(i + 1, len(ordenados)):
            if float(ordenados[i]["Valor"]) < float(ordenados[j]["Valor"]):
                ordenados[i], ordenados[j] = ordenados[j], ordenados[i]

    historico.append("Ordenação por valor")

    return ordenados


def maior_menor_valor(dados):
    if len(dados) == 0:
        print("Dataset vazio.")
        return

    maior = dados[0]
    menor = dados[0]

    for registro in dados:
        if float(registro["Valor"]) > float(maior["Valor"]):
            maior = registro

        if float(registro["Valor"]) < float(menor["Valor"]):
            menor = registro

    print("\nMaior valor:")
    exibir_registro(maior)

    print("\nMenor valor:")
    exibir_registro(menor)

    historico.append("Consulta de maior e menor valor")


def calcular_media(dados):
    if len(dados) == 0:
        print("Nenhum registro encontrado.")
        return

    soma = 0

    for registro in dados:
        soma += float(registro["Valor"])

    media = soma / len(dados)

    print(f"Média dos valores: {media:.2f}")

    historico.append("Cálculo da média")


def exibir_registro(registro):
    resultado = (
        registro["Período"],
        registro["Região ID"],
        registro["Valor"]
    )

    print("Período:", resultado[0])
    print("Região:", resultado[1])
    print("Valor:", resultado[2])
    print("------------------------")


def exibir_resultados(resultados):
    if len(resultados) == 0:
        print("Nenhum registro encontrado.")
        return

    for registro in resultados:
        exibir_registro(registro)

    print("Total de registros:", len(resultados))


def mostrar_historico():
    if len(historico) == 0:
        print("Nenhuma consulta realizada.")
        return

    print("Histórico de consultas:")

    while len(historico) > 0:
        print(historico.pop())



def menu_consultas(dados):
    while True:
        print("\n===== MÓDULO 3 - CONSULTAS =====")
        print("1 - Buscar por região")
        print("2 - Buscar por ano")
        print("3 - Filtrar por região e ano")
        print("4 - Calcular média")
        print("5 - Histórico de consultas")
        print("0 - Voltar ao menu principal")

        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            regiao = input("Digite o ID da região: ")
            resultado = buscar_regiao(dados, regiao)
            exibir_resultados(resultado)

        elif opcao == "2":
            ano = input("Digite o ano: ")
            resultado = buscar_periodo(dados, ano)
            exibir_resultados(resultado)

        elif opcao == "3":
            regiao = input("Digite o ID da região: ")
            ano = input("Digite o ano: ")
            resultado = filtrar_regiao_periodo(dados, regiao, ano)
            exibir_resultados(resultado)

        elif opcao == "4":
            calcular_media(dados)

        elif opcao == "5":
            mostrar_historico()

        elif opcao == "0":
            break

        else:
            print("Opção inválida.")

def menu_datasets(datasets):
    while True:
        print("\n===== MENU PRINCIPAL =====")
        print("1 - Homicídios de jovens")
        print("2 - Homicídios de mulheres")
        print("3 - Óbitos por arma de fogo")
        print("4 - Suicídios")
        print("0 - Sair")

        opcao = input("Escolha o tipo de consulta: ")

        if opcao == "1":
            menu_consultas(datasets["jovens"])

        elif opcao == "2":
            menu_consultas(datasets["mulheres"])

        elif opcao == "3":
            menu_consultas(datasets["armas"])

        elif opcao == "4":
            menu_consultas(datasets["suicidios"])

        elif opcao == "0":
            print("Programa encerrado.")
            break

        else:
            print("Opção inválida.")


datasets = {
    "jovens": dados_jovens,
    "mulheres": dados_mulheres,
    "armas": dados_armas,
    "suicidios": dados_suicidios
}

menu_datasets(datasets)
