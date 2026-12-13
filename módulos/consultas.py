
import csv
from pathlib import Path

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


def carregar_dados(nome_arquivo):
    caminho = PASTA_DADOS / nome_arquivo

    if not caminho.exists():
        raise FileNotFoundError(nome_arquivo)

    with open(caminho, "r", encoding="utf-8-sig", newline="") as f:
        amostra = f.read(4096)
        f.seek(0)

        try:
            separador = csv.Sniffer().sniff(amostra, delimiters=",;").delimiter
        except csv.Error:
            separador = ","

        leitor = csv.DictReader(f, delimiter=separador)

        if leitor.fieldnames is None:
            raise ValueError("O arquivo CSV está vazio.")

        leitor.fieldnames = [
            campo.strip().replace("\ufeff", "")
            for campo in leitor.fieldnames
        ]

        obrigatorios = ("Período", "Região ID", "Valor")

        if not all(campo in leitor.fieldnames for campo in obrigatorios):
            raise ValueError("As colunas do CSV não correspondem ao formato esperado.")

        dados = []

        for registro in leitor:
            regiao = registro["Região ID"].strip()

            if regiao not in ("6", "7"):
                dados.append(registro)

    return dados


def buscar_regiao(dados, regiao):
    historico.append("Busca pela região: " + str(regiao))
    return [r for r in dados if r["Região ID"].strip() == str(regiao).strip()]


def buscar_periodo(dados, ano):
    historico.append("Busca pelo ano: " + str(ano))
    return [r for r in dados if r["Período"].strip()[:4] == str(ano)]


def filtrar_regiao_periodo(dados, regiao, ano):
    historico.append("Filtro por região e ano")

    return [
        r for r in dados
        if r["Região ID"].strip() == str(regiao).strip()
        and r["Período"].strip()[:4] == str(ano)
    ]


def calcular_media(dados):
    if not dados:
        print("Nenhum registro encontrado.")
        return

    soma = sum(float(r["Valor"]) for r in dados)

    print(f"Média dos valores: {soma / len(dados):.2f}")
    historico.append("Cálculo da média")


def exibir_resultados(resultados):
    if not resultados:
        print("Nenhum registro encontrado.")
        return

    for registro in resultados:
        print("Período:", registro["Período"])
        print("Região:", registro["Região ID"])
        print("Valor:", registro["Valor"])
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
        print("===== MÓDULO 3 - CONSULTAS =====")
        print("1 - Buscar por região")
        print("2 - Buscar por ano")
        print("3 - Filtrar por região e ano")
        print("4 - Calcular média")
        print("5 - Histórico de consultas")
        print("0 - Voltar")

        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            regiao = input("Digite o ID da região: ")
            exibir_resultados(buscar_regiao(dados, regiao))

        elif opcao == "2":
            ano = input("Digite o ano: ")
            exibir_resultados(buscar_periodo(dados, ano))

        elif opcao == "3":
            regiao = input("Digite o ID da região: ")
            ano = input("Digite o ano: ")
            exibir_resultados(filtrar_regiao_periodo(dados, regiao, ano))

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
        print("===== MENU PRINCIPAL =====")

        for numero, informacoes in ARQUIVOS.items():
            print(numero, "-", informacoes["nome"])

        print("0 - Sair")

        opcao = input("Escolha o tipo de consulta: ")

        if opcao in ARQUIVOS:
            nome = ARQUIVOS[opcao]["nome"]
            arquivo = ARQUIVOS[opcao]["arquivo"]

            try:
                dados = carregar_dados(arquivo)

                print("Dataset selecionado:", nome)
                print("Registros carregados:", len(dados))

                menu_consultas(dados)

            except FileNotFoundError:
                print("Arquivo não encontrado:", arquivo)
                print("Verifique se os CSVs estão dentro da pasta dados.")

            except (KeyError, ValueError, csv.Error) as erro:
                print("Erro ao ler o CSV:", erro)

        elif opcao == "0":
            print("Programa encerrado.")
            break

        else:
            print("Opção inválida.")


menu_principal()
