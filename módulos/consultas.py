
from pathlib import Path
from importacao import importar_csv
from armazenamento import armazenar_dados

PASTA = Path(__file__).resolve().parent
PASTA_DADOS = PASTA / "dados"

ARQUIVOS = {
    "1": {
        "nome": "Homicídios de mulheres",
        "arquivo": "Homicidios_Mulheres_paises_regioes_regioes_dados.csv"
    },
    "2": {
        "nome": "Homicídios de jovens",
        "arquivo": "Homicidios_de_Jovens_paises_regioes_regioes_dados.csv"
    },
    "3": {
        "nome": "Óbitos por armas de fogo",
        "arquivo": "Obitos_por_Armas_de_Fogo_paises_regioes_regioes_dados.csv"
    },
    "4": {
        "nome": "Suicídios",
        "arquivo": "Suicidios_paises_regioes_estados_regioes_dados.csv"
    }
}

historico = []


def buscar_regiao(dados, regiao):
    historico.append("Busca pela região: " + str(regiao))
    return [r for r in dados if r["regiao_id"] == int(regiao)]


def buscar_periodo(dados, ano):
    historico.append("Busca pelo ano: " + str(ano))
    return [r for r in dados if r["periodo"] == str(ano)]


def filtrar_regiao_periodo(dados, regiao, ano):
    historico.append("Filtro por região e ano")

    return [
        r for r in dados
        if r["regiao_id"] == int(regiao)
        and r["periodo"] == str(ano)
    ]


def calcular_media(dados):
    if not dados:
        print("Nenhum registro encontrado.")
        return

    soma = sum(r["valor"] for r in dados)

    print(f"Média dos valores: {soma / len(dados):.2f}")
    historico.append("Cálculo da média")


def exibir_resultados(resultados):
    if not resultados:
        print("Nenhum registro encontrado.")
        return

    for registro in resultados:
        print("Período:", registro["periodo"])
        print("Região:", registro["regiao_id"])
        print("Valor:", registro["valor"])
        print("------------------------")

    print("Total de registros:", len(resultados))


def mostrar_historico():
    if not historico:
        print("Nenhuma consulta realizada.")
        return

    print("Histórico de consultas:")

    while historico:
        print(historico.pop())


def menu_consultas(dados):
    while True:
        print("\n===== MÓDULO 3 - CONSULTAS =====")
        print("1 - Buscar por região")
        print("2 - Buscar por ano")
        print("3 - Filtrar por região e ano")
        print("4 - Calcular média")
        print("5 - Histórico de consultas")
        print("0 - Voltar")

        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            regiao = input("Digite o ID da região: ")

            if regiao.isdigit():
                exibir_resultados(buscar_regiao(dados, regiao))
            else:
                print("ID inválido.")

        elif opcao == "2":
            ano = input("Digite o ano: ")

            if ano.isdigit():
                exibir_resultados(buscar_periodo(dados, ano))
            else:
                print("Ano inválido.")

        elif opcao == "3":
            regiao = input("Digite o ID da região: ")
            ano = input("Digite o ano: ")

            if regiao.isdigit() and ano.isdigit():
                exibir_resultados(filtrar_regiao_periodo(dados, regiao, ano))
            else:
                print("Região ou ano inválido.")

        elif opcao == "4":
            calcular_media(dados)

        elif opcao == "5":
            mostrar_historico()

        elif opcao == "0":
            break

        else:
            print("Opção inválida.")


def menu_principal():
    while True:
        print("\n===== MENU PRINCIPAL =====")

        for numero, informacoes in ARQUIVOS.items():
            print(numero, "-", informacoes["nome"])

        print("0 - Sair")

        opcao = input("Escolha o dataset: ")

        if opcao in ARQUIVOS:
            nome = ARQUIVOS[opcao]["nome"]
            arquivo = ARQUIVOS[opcao]["arquivo"]
            caminho = PASTA_DADOS / arquivo

            try:
                linhas = importar_csv(caminho)
                dados = armazenar_dados(linhas)

                print("\nDataset selecionado:", nome)
                print("Registros armazenados:", len(dados))

                menu_consultas(dados)

            except FileNotFoundError:
                print("Arquivo não encontrado:", caminho)

            except (ValueError, IndexError) as erro:
                print("Erro ao processar os dados:", erro)

        elif opcao == "0":
            print("Programa encerrado.")
            break

        else:
            print("Opção inválida.")


menu_principal()
