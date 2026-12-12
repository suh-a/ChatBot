from arquivos import salvar_json
from menus import MENU_TIPO_ATENDIMENTO, MENU_CONVENIOS, selecionar_opcao
from validacoes import confirmar_operacao, validar_cpf, validar_nome, validar_opcao


def verificar_disponibilidade(agendamentos, profissional, horario):
    for consulta in agendamentos:
        if consulta["profissional"] == profissional and consulta["data_horario"] == horario:
            return False
    return True


def construir_matriz_disponibilidade(profissionais, horarios, agendamentos):
    matriz = []
    for profissional in profissionais:
        linha = []
        for horario in horarios:
            livre = verificar_disponibilidade(agendamentos, profissional["nome"], horario)
            linha.append(livre)
        matriz.append(linha)
    return matriz


def buscar_agendamentos(agendamentos, cpf_paciente, cpf_responsavel):
    indices = []
    for indice in range(len(agendamentos)):
        consulta = agendamentos[indice]
        if consulta["cpf_paciente"] == cpf_paciente and consulta["cpf_responsavel"] == cpf_responsavel:
            indices.append(indice)
    return indices


def exibir_agendamento(consulta):
    print("Paciente:", consulta["paciente"])
    print("Especialidade:", consulta["especialidade"])
    print("Profissional:", consulta["profissional"])
    print("Modalidade:", consulta["modalidade"])
    print("Data e horário:", consulta["data_horario"])
    print("Atendimento:", consulta["tipo_atendimento"])
    print("Pagamento:", consulta["forma_pagamento"])
    if consulta["convenio"] != "":
        print("Convênio:", consulta["convenio"])


def escolher_profissional(profissionais):
    especialidades = []
    for profissional in profissionais:
        if profissional["especialidade"] not in especialidades:
            especialidades.append(profissional["especialidade"])
    escolha = selecionar_opcao("ESPECIALIDADES", especialidades)
    especialidade = especialidades[int(escolha) - 1]
    encontrados = []
    nomes = []
    for profissional in profissionais:
        if profissional["especialidade"] == especialidade:
            encontrados.append(profissional)
            nomes.append(profissional["nome"])
    if len(encontrados) == 1:
        print("\nProfissional disponível:", nomes[0])
        return encontrados[0]
    escolha = selecionar_opcao("PROFISSIONAIS", nomes)
    return encontrados[int(escolha) - 1]


def escolher_horario(agendamentos, profissional, catalogo):
    profissionais = catalogo["profissionais"]
    horarios = catalogo["horarios"]
    matriz = construir_matriz_disponibilidade(profissionais, horarios, agendamentos)
    livres = []
    for linha in range(len(profissionais)):
        if profissionais[linha]["nome"] == profissional:
            for coluna in range(len(horarios)):
                if matriz[linha][coluna]:
                    livres.append(horarios[coluna])
    if len(livres) == 0:
        return ""
    escolha = selecionar_opcao("HORÁRIOS DISPONÍVEIS", livres)
    return livres[int(escolha) - 1]


def agendar_consulta(responsavel, agendamentos, catalogo, arquivo):
    tipo = selecionar_opcao("TIPO DE ATENDIMENTO", MENU_TIPO_ATENDIMENTO)
    if tipo == "3":
        return "\nRetornando ao menu inicial..."

    paciente = validar_nome("\nNome completo da criança: ")
    cpf_paciente = validar_cpf()
    convenio = ""
    atendimento = "Particular"
    if tipo == "1":
        atendimento = "Convênio"
        escolha = selecionar_opcao("Selecione o seu convênio:", MENU_CONVENIOS, "Digite a opção desejada: ")
        convenio = MENU_CONVENIOS[int(escolha) - 1]

    profissional = escolher_profissional(catalogo["profissionais"])
    modalidades = ["Presencial", "On-line"]
    escolha = selecionar_opcao("MODALIDADE", modalidades)
    modalidade = modalidades[int(escolha) - 1]
    horario = escolher_horario(agendamentos, profissional["nome"], catalogo)
    if horario == "":
        return "\nNão há horários disponíveis para esse profissional."

    pagamento = "Convênio"
    if atendimento == "Particular":
        pagamentos = ["Pix", "Cartão"]
        escolha = selecionar_opcao("FORMAS DE PAGAMENTO", pagamentos)
        pagamento = pagamentos[int(escolha) - 1]

    consulta = {
        "responsavel": responsavel["nome"],
        "cpf_responsavel": responsavel["cpf"],
        "paciente": paciente,
        "cpf_paciente": cpf_paciente,
        "especialidade": profissional["especialidade"],
        "profissional": profissional["nome"],
        "modalidade": modalidade,
        "data_horario": horario,
        "tipo_atendimento": atendimento,
        "convenio": convenio,
        "forma_pagamento": pagamento
    }
    print("\n--- RESUMO DO AGENDAMENTO ---")
    exibir_agendamento(consulta)
    if confirmar_operacao("Confirmar agendamento?"):
        agendamentos.append(consulta)
        salvar_json(arquivo, agendamentos)
        return "\nConsulta agendada com sucesso!"
    return "\nAgendamento não realizado."


def consultar_agendamentos(responsavel, agendamentos):
    cpf_paciente = validar_cpf()
    indices = buscar_agendamentos(agendamentos, cpf_paciente, responsavel["cpf"])
    if len(indices) == 0:
        print("\nNão há consultas para esse CPF vinculadas ao responsável identificado.")
    for numero in range(len(indices)):
        print("\nConsulta", numero + 1)
        exibir_agendamento(agendamentos[indices[numero]])
    return indices


def selecionar_consulta(responsavel, agendamentos):
    indices = consultar_agendamentos(responsavel, agendamentos)
    if len(indices) == 0:
        return -1
    if len(indices) == 1:
        return indices[0]
    opcoes = []
    for numero in range(len(indices)):
        opcoes.append(str(numero + 1))
    escolha = validar_opcao("\nNúmero da consulta que deseja selecionar: ", opcoes)
    return indices[int(escolha) - 1]


def reagendar_consulta(responsavel, agendamentos, catalogo, arquivo):
    indice = selecionar_consulta(responsavel, agendamentos)
    if indice == -1:
        return "\nRetornando ao menu inicial..."
    consulta = agendamentos[indice]
    print("\nHorário atual:", consulta["data_horario"])
    novo_horario = escolher_horario(agendamentos, consulta["profissional"], catalogo)
    if novo_horario == "":
        return "\nNão há outro horário disponível. A consulta foi mantida."
    print("Novo horário:", novo_horario)
    if confirmar_operacao("Confirmar reagendamento?"):
        consulta["data_horario"] = novo_horario
        salvar_json(arquivo, agendamentos)
        return "\nConsulta reagendada com sucesso!"
    return "\nReagendamento não realizado. O horário original foi mantido."


def cancelar_consulta(responsavel, agendamentos, arquivo):
    indice = selecionar_consulta(responsavel, agendamentos)
    if indice == -1:
        return "\nRetornando ao menu inicial..."
    print("\n--- CONSULTA SELECIONADA ---")
    exibir_agendamento(agendamentos[indice])
    if confirmar_operacao("Confirma o cancelamento dessa consulta?"):
        agendamentos.pop(indice)
        salvar_json(arquivo, agendamentos)
        return "\nConsulta cancelada com sucesso!"
    return "\nCancelamento não realizado. Sua consulta foi mantida."


def consultar_link(responsavel, agendamentos):
    cpf_paciente = validar_cpf()
    indices = buscar_agendamentos(agendamentos, cpf_paciente, responsavel["cpf"])
    encontrou = False
    for indice in indices:
        consulta = agendamentos[indice]
        if consulta["modalidade"] == "On-line":
            encontrou = True
            print("\n--- CONSULTA ON-LINE ---")
            exibir_agendamento(consulta)
            print("O link será disponibilizado pela equipe da clínica.")
    if not encontrou:
        return "\nNenhuma consulta on-line encontrada para esse CPF e responsável."
    return ""
