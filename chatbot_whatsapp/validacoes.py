def validar_campo_obrigatorio(mensagem):
    valor = input(mensagem).strip()
    while valor == "":
        print("Este campo é obrigatório.")
        valor = input(mensagem).strip()
    return valor


def validar_nome(mensagem):
    nome = validar_campo_obrigatorio(mensagem)
    while len(nome.split()) < 2:
        print("Por favor, informe o nome completo.")
        nome = validar_campo_obrigatorio(mensagem)
    return nome


def validar_cpf(mensagem="CPF da criança (11 números, sem pontuação): "):
    cpf = input(mensagem).strip()
    while len(cpf) != 11 or not cpf.isascii() or not cpf.isdigit():
        print("CPF inválido. Digite 11 números, sem pontuação.")
        cpf = input(mensagem).strip()
    return cpf


def validar_opcao(mensagem, opcoes):
    escolha = input(mensagem).strip()
    while escolha not in opcoes:
        print("Opção inválida. Escolha uma das opções apresentadas.")
        escolha = input(mensagem).strip()
    return escolha


def confirmar_operacao(mensagem):
    resposta = input("\n" + mensagem + " (S/N): ").strip().upper()
    while resposta not in ["S", "N"]:
        resposta = input("Responda S para confirmar ou N para desistir: ").strip().upper()
    return resposta == "S"
