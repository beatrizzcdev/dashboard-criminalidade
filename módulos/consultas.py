historico = []


def buscar_regiao(dados, regiao_id):
    encontrados = []

    for registro in dados:
        if str(registro["regiao_id"]) == str(regiao_id):
            encontrados.append(registro)

    historico.append("Busca pela região: " + str(regiao_id))

    return encontrados


def buscar_periodo(dados, ano):
    encontrados = []

    for registro in dados:
        if registro["periodo"] == str(ano):
            encontrados.append(registro)

    historico.append("Busca pelo ano: " + str(ano))

    return encontrados


def filtrar_regiao_periodo(dados, regiao_id, ano):
    encontrados = []

    for registro in dados:
        if str(registro["regiao_id"]) == str(regiao_id) and registro["periodo"] == str(ano):
            encontrados.append(registro)

    historico.append("Filtro por região e ano")

    return encontrados


def calcular_media(dados):
    if len(dados) == 0:
        print("Nenhum registro encontrado.")
        return

    soma = 0

    for registro in dados:
        soma = soma + registro["valor"]

    media = soma / len(dados)

    print(f"Média dos valores: {media:.2f}")

    historico.append("Cálculo da média")


def exibir_registro(registro):
    print("Período:", registro["periodo"])
    print("Região:", registro["regiao_id"])
    print("Valor:", registro["valor"])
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

    for consulta in historico:
        print(consulta)


def menu_consultas(dados):
    while True:
        print("===== MÓDULO 3 - CONSULTAS =====")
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
        print("===== MENU DE CONSULTAS =====")
        print("1 - Homicídios de jovens")
        print("2 - Homicídios de mulheres")
        print("3 - Óbitos por armas de fogo")
        print("4 - Suicídios")
        print("0 - Voltar ao menu principal")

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
            break

        else:
            print("Opção inválida.")