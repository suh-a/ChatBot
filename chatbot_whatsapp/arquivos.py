import json
from pathlib import Path
from dicionarios import dados_iniciais


PASTA_DADOS = Path(__file__).resolve().parent.parent / "dados"


def carregar_json(arquivo):
    with open(arquivo, "r", encoding="utf-8-sig") as entrada:
        return json.load(entrada)


def salvar_json(arquivo, dados):
    with open(arquivo, "w", encoding="utf-8") as saida:
        json.dump(dados, saida, ensure_ascii=False, indent=4)


def inicializar_arquivos():
    PASTA_DADOS.mkdir(parents=True, exist_ok=True)
    dados = {}
    for nome in dados_iniciais:
        arquivo = PASTA_DADOS / (nome + ".json")
        if not arquivo.exists():
            salvar_json(arquivo, dados_iniciais[nome])
        dados[nome] = carregar_json(arquivo)
        if nome == "faq":
            atualizado = False
            for pergunta in dados_iniciais["faq"]:
                if pergunta not in dados["faq"]:
                    dados["faq"][pergunta] = dados_iniciais["faq"][pergunta]
                    atualizado = True
            if atualizado:
                salvar_json(arquivo, dados["faq"])
    return dados
