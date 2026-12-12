from validacoes import validar_cpf, validar_nome
from dicionarios import saudacao as saudacoes_padrao
from dicionarios import intencoes, respostas, operacoes_atendimento, substituicoes
from arquivos import salvar_json
import random


def apresentar_saudacao():
    saudacoes = [
        saudacoes_padrao["Olá"],
        "Sou a assistente virtual da clínica.",
        "Estou aqui para ajudar com o atendimento da sua criança."
    ]
    print("\n======================================")
    print("          CLÍNICA CRESCER BEM")
    print("======================================")
    for saudacao in saudacoes:
        print(saudacao)


def identificar_responsavel():
    nome = validar_nome("\nNome completo do responsável: ")
    cpf = validar_cpf("CPF do responsável (11 números, sem pontuação): ")
    return {"nome": nome, "cpf": cpf}


def normalizar_mensagem(mensagem):
    mensagem = mensagem.lower().strip()
    for caractere in substituicoes:
        mensagem = mensagem.replace(caractere, substituicoes[caractere])
    for sinal in ["?", "!", ".", ",", ";", ":", "(", ")"]:
        mensagem = mensagem.replace(sinal, " ")
    return " ".join(mensagem.split())


def identificar_intencao(mensagem):
    mensagem = " " + normalizar_mensagem(mensagem) + " "
    prioridades = [
        "emergencia", "despedida", "voltar", "negacao", "identificacao_atendente",
        "atendente_real", "preco", "duracao_tratamento", "acompanhamento",
        "link_consulta", "reagendamento", "cancelamento", "consulta_agendamento",
        "reembolso", "particular", "convenios", "pagamento", "horario_funcionamento",
        "endereco", "duracao_consulta", "atraso", "especialidades", "consulta_online",
        "documentos", "encaminhamento", "autismo", "diagnostico", "idade",
        "atendimento_infantil", "reclamacao", "agendamento", "resposta_positiva",
        "pedido_ajuda", "agradecimento", "saudacao", "como_voce_esta", "confirmacao"
    ]
    for intencao in prioridades:
        for expressao in intencoes[intencao]:
            # Os espaços evitam encontrar "oi" dentro de "foi".
            if " " + expressao + " " in mensagem:
                return intencao
    return "nao_compreendido"


def gerar_resposta(intencao):
    if intencao not in respostas:
        intencao = "nao_compreendido"
    return random.choice(respostas[intencao])


def registrar_historico(historico, arquivo, intencao, resposta):
    # O texto livre pode conter dados pessoais ou médicos; não é persistido.
    registro = {
        "pergunta": "[Conteúdo livre não registrado]",
        "intencao": intencao,
        "resposta": resposta
    }
    historico.append(registro)
    salvar_json(arquivo, historico)


def atendimento_virtual(responsavel, historico, arquivo_historico):
    nome = responsavel["nome"]
    print("\nRebecca: Olá, " + nome + "! 😊 Meu nome é Rebecca, sou a assistente virtual da Clínica Crescer Bem. É um prazer atender você! Como posso ajudar hoje?")
    operacao_pendente = ""
    conversando = True
    while conversando:
        mensagem = input("\nVocê: ")
        intencao = identificar_intencao(mensagem)
        opcao = ""
        if intencao == "confirmacao" and operacao_pendente != "":
            opcao = operacao_pendente
            resposta = "Certo! Vou direcionar você para a opção " + opcao + " do menu."
            conversando = False
        else:
            # Uma nova dúvida ou recusa encerra o pedido anterior de confirmação.
            operacao_pendente = ""
            resposta = gerar_resposta(intencao)
            if intencao in operacoes_atendimento:
                operacao_pendente = operacoes_atendimento[intencao]
            elif intencao == "voltar" or intencao == "despedida":
                conversando = False
        if intencao == "pedido_ajuda":
            print("Rebecca: " + nome + "! " + resposta)
        else:
            print("Rebecca: " + resposta)
        registrar_historico(historico, arquivo_historico, intencao, resposta)
        if not conversando:
            return opcao
