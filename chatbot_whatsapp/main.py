from arquivos import PASTA_DADOS, inicializar_arquivos
from agendamentos import (
    agendar_consulta, consultar_agendamentos, reagendar_consulta,
    cancelar_consulta, consultar_link
)
from atendimento import apresentar_saudacao, identificar_responsavel, atendimento_virtual
from menus import MENU_PRINCIPAL, selecionar_opcao


def executar():
    dados = inicializar_arquivos()
    arquivo_agendamentos = PASTA_DADOS / "agendamentos.json"
    agendamentos = dados["agendamentos"]
    catalogo = dados["profissionais"]

    apresentar_saudacao()
    responsavel = identificar_responsavel()
    print("\nPrazer em conhecer você,", responsavel["nome"] + "!")

    continuar = True
    while continuar:
        opcao = selecionar_opcao("MENU INICIAL", MENU_PRINCIPAL, responsavel["nome"] + ", escolha uma opção: ")
        if opcao == "6":
            opcao = atendimento_virtual(responsavel, dados["historico"], PASTA_DADOS / "historico.json")
        if opcao == "1":
            print(agendar_consulta(responsavel, agendamentos, catalogo, arquivo_agendamentos))
        elif opcao == "2":
            consultar_agendamentos(responsavel, agendamentos)
        elif opcao == "3":
            print(reagendar_consulta(responsavel, agendamentos, catalogo, arquivo_agendamentos))
        elif opcao == "4":
            print(cancelar_consulta(responsavel, agendamentos, arquivo_agendamentos))
        elif opcao == "5":
            print(consultar_link(responsavel, agendamentos))
        elif opcao == "7":
            print("\nObrigado pelo contato,", responsavel["nome"] + "!")
            print("A Crescer Bem deseja um ótimo dia!")
            continuar = False


if __name__ == "__main__":
    executar()
