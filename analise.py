import csv
import argparse

def ler_resultados(caminho, ativo=None):
    """Lê os resultados do CSV, opcionalmente filtrados por ativo."""
    resultados = []
    with open(caminho, newline="") as f:
        for linha in csv.DictReader(f):
            if ativo is not None and linha["ativo"] != ativo:
                continue
            resultados.append(float(linha["resultado"]))
    return resultados


def total(resultados):
    """Devolve a soma de todos os resultados."""
    return sum(resultados)


def win_rate(resultados):
    """Devolve a fração de trades ganhadores (entre 0 e 1)."""
    if not resultados:
        return 0
    return sum(1 for n in resultados if n > 0) / len(resultados)


def ganho_medio(resultados):
    """Média dos resultados positivos. Devolve 0 se não houver."""
    ganhos = [n for n in resultados if n > 0]
    if not ganhos:
        return 0
    return sum(ganhos) / len(ganhos)


def perda_media(resultados):
    """Média dos resultados negativos. Devolve 0 se não houver."""
    perdas = [n for n in resultados if n < 0]
    if not perdas:
        return 0
    return sum(perdas) / len(perdas)

def expectancy(resultados):
    if not resultados:
        return 0
    expect = sum(resultados) / len(resultados)
    return expect

def max_drawdown(resultados):
    max_drawdown = 0
    pico = 0
    capital = 0
    for n in resultados:
        capital += n
        if capital > pico:
            pico = capital
        drawdown = pico - capital
        if drawdown > max_drawdown:
            max_drawdown = drawdown
    return max_drawdown

def main():
    parser = argparse.ArgumentParser(description="Analisa um diário de trades em CSV.")
    parser.add_argument(
        "ficheiro",
        nargs="?",                      
        default="exemplo_trades.csv",   
        help="caminho para o ficheiro CSV (por omissão: exemplo_trades.csv)",
    )
    parser.add_argument("--ativo", help="analisar apenas este ativo (ex.: EURUSD)")
    args = parser.parse_args()

    resultados = ler_resultados(args.ficheiro, args.ativo)
    if not resultados:
        if args.ativo is None:
            print("Sem trades.")
        else:
            print(f"Sem trades para o ativo {args.ativo}.")
        return

    print(f"Total:        {total(resultados):.2f}")
    print(f"Win rate:     {win_rate(resultados):.1%}")
    print(f"Ganho médio:  {ganho_medio(resultados):.2f}")
    print(f"Perda média:  {perda_media(resultados):.2f}")
    print(f"Expectancy:   {expectancy(resultados):.2f}")
    print(f"Drawdown máx: {max_drawdown(resultados):.2f}")

if __name__ == "__main__":
    main()
