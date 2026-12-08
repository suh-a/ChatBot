import json

faq = {   
    "Tenho dúvidas a respeito da minha consulta" : "Quais seriam as suas dúvidas?",
    "Qual a duração média da consulta?" : "A consulta dura em torno de 1 hora",
    "Qual a tolerancia de atraso permitida?" : "No máximo 15 min",
    "Qual o horário de funcionamento?" : "9h as 18h",
    "Qual o endereço da clínica?" : "Getúlio Vargas, nº 1000",
    "Se eu cancelar a consulta o dinheiro é reembolsado?" : "Sim"
}

with open("chatbot_whatsApp/faq.json", "w", encoding="utf-8") as arquivo:
    json.dump(faq, arquivo, ensure_ascii=False, indent=4)

print("Dados salvos com sucesso!")  



def carregar_json(arquivo):
    with open(arquivo, "r", encoding="utf-8") as f:
        return json.load(f)

def registrar_historico(remetente, pergunta, resposta):
    historico = carregar_json("historico.json")

    registro = {
        "remetente" : remetente,
        "pergunta" : pergunta,
        "reposta" : resposta
    }




saudacoes = [
    "Olá! Seja bem-vindo(a) à Crescer Bem!",
    "Sou a assistente virtual da clínica.",
    "Estou aqui para ajudar com seu atendimento."
]

saudacao = {
    "Oi" : "Olá! Seja bem-vindo(a) à Crescer Bem!",
    "Olá" : "Olá! Seja bem-vindo(a) à Crescer Bem!"
}  



menuInicial = [
    "1 - Agendar consulta",
    "2 - Consultar agendamentos",
    "3 - Reagendar consulta",
    "4 - Cancelar consulta",
    "5 - Link da consulta on-line",
    "6 - Falar com um atendente",
    "7 - Encerrar atendimento"
]

menuTipoAtendimento = [
    "1 - Convênio",
    "2 - Particular",
    "3 - Voltar ao menu inicial"
]

especialidades = [
    "Psicologia",
    "Fonoaudiologia",
    "Terapia Ocupacional",
    "Psicopedagogia"
]

profissionais = [
    "Dra. Ana - Psicologia",
    "Dra. Beatriz - Fonoaudiologia",
    "Dr. Carlos - Terapia Ocupacional",
    "Dra. Marina - Psicopedagogia"
]

horarios = [
    "12/12/2026 - 15:20",
    "22/12/2026 - 07:40",
    "28/12/2026 - 08:20",
    "30/12/2026 - 10:00"
]

formasPagamento = [
    "1 - Pix",
    "2 - Cartão"
]

agendamentos = []



def validarCPF():
    cpf = input("Informe o CPF (11 números, sem pontuação): ").strip()
    while len(cpf) != 11 or not cpf.isascii() or not cpf.isdigit():
        print("CPF inválido. Digite 11 números, sem pontuação.")
        cpf = input("Informe o CPF: ").strip()
    return cpf


def validarNome(mensagem):
    nome = input(mensagem).strip()
    while len(nome.split()) < 2:
        nome = input("Por favor, informe o nome completo: ").strip()
    return nome


def exibirMenu(menu):
    for item in menu:
        print(item)


def validarOpcao(mensagem, opcoes, mensagemErro):
    escolha = input(mensagem).strip()
    while escolha not in opcoes:
        escolha = input(mensagemErro).strip()
    return escolha


def confirmarOperacao(mensagem):
    confirmar = input(mensagem).strip().upper()
    while confirmar not in ["S", "N"]:
        confirmar = input("Responda S para confirmar ou N para desistir: ").strip().upper()
    return confirmar


print("\n======================================")
print("          CLÍNICA CRESCER BEM")
print("======================================")

exibirMenu(saudacoes)

responsavel = validarNome("Nome completo do responsável: ")
print("CPF do responsável:")
cpfResponsavel = validarCPF()


print("\nPrazer em conhecer você,", responsavel + "!")

continuar = True

while continuar == True:
    print("\n========== MENU INICIAL ==========")
    exibirMenu(menuInicial)
    opcao = input("\n" + responsavel + ", escolha uma opção: ").strip()

    if opcao == "1":
        print("\n========== TIPO DE ATENDIMENTO ==========")
        exibirMenu(menuTipoAtendimento)
        tipoAtendimento = validarOpcao("\nEscolha uma opção: ", ["1", "2", "3"], "Opção inválida. Escolha 1, 2 ou 3: ")
        if tipoAtendimento == "3":
            print("\nRetornando ao menu inicial...")
        else:
            if tipoAtendimento == "1":
                atendimento = "Convênio"
            else:
                atendimento = "Particular"
            print("\n--- AGENDAMENTO ---")
            paciente = validarNome("Nome completo da criança: ")
            print("CPF da criança:")
            cpf = validarCPF()

            convenio = ""
            if atendimento == "Convênio":
                convenio = input("Informe o nome do convênio: ").strip()
                while convenio == "":
                    convenio = input("Por favor, informe o nome do convênio: ").strip()

            print("\nEspecialidades disponíveis:")
            opcoesEspecialidades = []
            for i in range(len(especialidades)):
                print(i + 1, "-", especialidades[i])
                opcoesEspecialidades.append(str(i + 1))
            escolhaEspecialidade = validarOpcao("\nEscolha a especialidade: ", opcoesEspecialidades, "Opção inválida. Escolha uma especialidade da lista: ")
            indiceEspecialidade = int(escolhaEspecialidade) - 1
            especialidade = especialidades[indiceEspecialidade]

            profissional = profissionais[indiceEspecialidade]
            print("\nProfissional disponível:", profissional)

            print("\n1 - Presencial\n2 - On-line")
            escolhaModalidade = validarOpcao("\nEscolha a modalidade: ", ["1", "2"], "Modalidade inválida. Escolha 1 ou 2: ")
            if escolhaModalidade == "1":
                modalidade = "Presencial"
            else:
                modalidade = "On-line"

            opcoesHorarios = []
            print("\nDatas e horários (agenda simulada):")
            for i in range(len(horarios)):
                ocupado = False
                for consulta in agendamentos:
                    if consulta[4] == profissional and consulta[6] == horarios[i]:
                        ocupado = True
                if ocupado:
                    print(i + 1, "-", horarios[i], "(ocupado)")
                else:
                    print(i + 1, "-", horarios[i])
                    opcoesHorarios.append(str(i + 1))

            if len(opcoesHorarios) == 0:
                print("Não há horários disponíveis para este profissional.")
            else:
                escolhaHorario = validarOpcao("\nEscolha um horário disponível: ", opcoesHorarios, "Horário inválido ou ocupado. Escolha um horário disponível: ")
                horario = horarios[int(escolhaHorario) - 1]
                pagamento = "Convênio"
                convenioConsulta = convenio
                if atendimento == "Particular":
                    convenioConsulta = ""
                    print("\nFormas de pagamento:")
                    exibirMenu(formasPagamento)
                    escolhaPagamento = validarOpcao("\nEscolha a forma de pagamento: ", ["1", "2"], "Opção inválida. Escolha 1 ou 2: ")
                    if escolhaPagamento == "1":
                        pagamento = "Pix"
                    else:
                        pagamento = "Cartão"

                
                print("\n--- CONFIRMAÇÃO DO AGENDAMENTO ---")
                print("Responsável:", responsavel)
                print("CPF do responsável:", cpfResponsavel)
                print("Paciente:", paciente)
                print("CPF da criança:", cpf)
                print("Especialidade:", especialidade)
                print("Profissional:", profissional)
                print("Modalidade:", modalidade)
                print("Data e horário:", horario)
                print("Atendimento:", atendimento)
                if convenioConsulta != "":
                    print("Convênio:", convenioConsulta)
                print("Pagamento:", pagamento)
                confirmar = confirmarOperacao("Confirmar agendamento? (S/N): ")
                if confirmar == "S":
                    agendamentos.append([
                        responsavel, cpf, paciente, especialidade, profissional,
                        modalidade, horario, atendimento, pagamento, convenioConsulta,
                        cpfResponsavel
                    ])
                    print("Consulta agendada com sucesso!")
                else:
                    print("Agendamento não realizado.")

    elif opcao in ["2", "3", "4"]:
        print("CPF da criança:")
        cpf = validarCPF()
        consultasDoCpf = []
        print("\n--- AGENDAMENTOS DA CRIANÇA ---")
        for i in range(len(agendamentos)):
            if agendamentos[i][1] == cpf:
                consultasDoCpf.append(i)
                print("\nConsulta:", len(consultasDoCpf))
                print("Responsável:", agendamentos[i][0])
                print("CPF do responsável:", agendamentos[i][10])
                print("Paciente:", agendamentos[i][2])
                print("Especialidade:", agendamentos[i][3])
                print("Profissional:", agendamentos[i][4])
                print("Modalidade:", agendamentos[i][5])
                print("Data e horário:", agendamentos[i][6])
                print("Atendimento:", agendamentos[i][7])
                print("Pagamento:", agendamentos[i][8])
                if agendamentos[i][9] != "":
                    print("Convênio:", agendamentos[i][9])

        if len(consultasDoCpf) == 0:
            print("Nenhum agendamento encontrado para este CPF.")
        elif opcao in ["3", "4"]:
            opcoesConsultas = []
            for i in range(len(consultasDoCpf)):
                opcoesConsultas.append(str(i + 1))
            escolha = validarOpcao("\nNúmero da consulta que deseja selecionar: ", opcoesConsultas, "Consulta inválida. Escolha um número da lista: ")
            indiceConsulta = consultasDoCpf[int(escolha) - 1]
            print("\nPaciente selecionado:", agendamentos[indiceConsulta][2])
            print("Profissional:", agendamentos[indiceConsulta][4])
            print("Modalidade:", agendamentos[indiceConsulta][5])
            print("Data e horário atuais:", agendamentos[indiceConsulta][6])

            if opcao == "3":
                opcoesHorarios = []
                print("\nNovas datas e horários:")
                for i in range(len(horarios)):
                    ocupado = False
                    for j in range(len(agendamentos)):
                        if j != indiceConsulta and agendamentos[j][4] == agendamentos[indiceConsulta][4] and agendamentos[j][6] == horarios[i]:
                            ocupado = True
                    if horarios[i] == agendamentos[indiceConsulta][6]:
                        print(i + 1, "-", horarios[i], "(horário atual)")
                    elif ocupado:
                        print(i + 1, "-", horarios[i], "(ocupado)")
                    else:
                        print(i + 1, "-", horarios[i])
                        opcoesHorarios.append(str(i + 1))
                if len(opcoesHorarios) == 0:
                    print("Não há outro horário disponível para este profissional.")
                else:
                    novaEscolha = validarOpcao("\nEscolha o novo horário disponível: ", opcoesHorarios, "Horário inválido, ocupado ou igual ao atual. Escolha outro: ")
                    novoHorario = horarios[int(novaEscolha) - 1]
                    print("Novo horário:", novoHorario)
                    confirmar = confirmarOperacao("Confirmar reagendamento? (S/N): ")
                    if confirmar == "S":
                        agendamentos[indiceConsulta][6] = novoHorario
                        print("Consulta reagendada com sucesso!")
                    else:
                        print("Reagendamento não realizado. O horário original foi mantido.")
            else:
                confirmar = confirmarOperacao("Confirma o cancelamento? (S/N): ")
                if confirmar == "S":
                    agendamentos.pop(indiceConsulta)
                    print("Consulta cancelada com sucesso!")
                else:
                    print("Cancelamento não realizado. Sua consulta foi mantida.")

    elif opcao == "5":
        print("CPF da criança:")
        cpf = validarCPF()
        encontrou = False
        for consulta in agendamentos:
            if consulta[1] == cpf and consulta[5] == "On-line":
                encontrou = True
                print("\nPaciente:", consulta[2])
                print("Especialidade:", consulta[3])
                print("Profissional:", consulta[4])
                print("Data e horário:", consulta[6])
                print("O link será disponibilizado pela equipe da clínica.")
        if not encontrou:
            print("\nNenhuma consulta on-line encontrada para este CPF.")

    elif opcao == "6":
        print("\nO atendimento com um atendente será implementado futuramente.")

    elif opcao == "7":
        print("\nObrigado pelo contato,", responsavel + "!")
        print("A Crescer Bem deseja um ótimo dia!")
        continuar = False
    else:
        print("\nOpção inválida. Escolha um número de 1 a 7.")
