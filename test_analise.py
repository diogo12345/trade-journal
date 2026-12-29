from analise import win_rate, ganho_medio, expectancy, max_drawdown, ler_resultados, main

DADOS = [50.0, -20.0, 35.5, -15.0]


def test_win_rate():
    assert win_rate(DADOS) == 0.5


def test_ganho_medio():
    assert ganho_medio(DADOS) == 42.75


def test_ganho_medio_sem_ganhos():
    assert ganho_medio([-1.0, -2.0]) == 0


def test_max_drawdown():
    assert max_drawdown(DADOS) == 20.0


def test_max_drawdown_lista_vazia():
    assert max_drawdown([]) == 0

def test_expectancy():
    assert expectancy(DADOS) == 12.625

def test_ler_resultados():
    assert ler_resultados("exemplo_trades.csv") == [50.0, -20.0, 35.5, -15.0]


def test_filtrar_por_ativo(tmp_path):
    ficheiro = tmp_path / "trades.csv"
    ficheiro.write_text(
        "data,ativo,resultado\n"
        "2026-10-01,EURUSD,50\n"
        "2026-10-02,EURUSD2,100\n"
        "2026-10-03,EURUSD,-15\n"
    )
    assert ler_resultados(ficheiro) == [50, 100, -15]
    assert ler_resultados(ficheiro, ativo="EURUSD") == [50, -15]


def test_ativo_inexistente(monkeypatch, capsys):
    monkeypatch.setattr("sys.argv", ["analise.py", "exemplo_trades.csv", "--ativo", "GBPJPY"])
    main()
    assert capsys.readouterr().out == "Sem trades para o ativo GBPJPY.\n"
