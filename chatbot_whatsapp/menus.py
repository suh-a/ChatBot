from validacoes import validar_opcao


MENU_PRINCIPAL = [
    "Agendar consulta", "Consultar agendamentos", "Reagendar consulta",
    "Cancelar consulta", "Link da consulta on-line", "Falar com um atendente",
    "Encerrar atendimento"
]
MENU_TIPO_ATENDIMENTO = ["Convênio", "Particular", "Voltar ao menu inicial"]
MENU_CONVENIOS = ["Hapvida", "SulAmérica", "Unimed", "Amil"]


def exibir_menu(titulo, itens):
    print("\n========== " + titulo + " ==========")
    for indice in range(len(itens)):
        print(indice + 1, "-", itens[indice])


def selecionar_opcao(titulo, itens, mensagem="Escolha uma opção: "):
    exibir_menu(titulo, itens)
    opcoes = []
    for indice in range(len(itens)):
        opcoes.append(str(indice + 1))
    return validar_opcao("\n" + mensagem, opcoes)
