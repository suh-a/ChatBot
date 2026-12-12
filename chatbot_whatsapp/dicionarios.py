faq = {'Tenho dúvidas a respeito da minha consulta': 'Quais seriam as suas dúvidas?',
 'Qual a duração média da consulta?': 'A consulta dura em torno de 1 hora',
 'Qual a tolerancia de atraso permitida?': 'No máximo 15 min',
 'Qual o horário de funcionamento?': '9h as 18h',
 'Qual o endereço da clínica?': 'Getúlio Vargas, nº 1000',
 'Se eu cancelar a consulta o dinheiro é reembolsado?': 'Sim',
 'Onde fica a clínica?': 'Estamos localizados na Avenida Getúlio Vargas, nº 1000.',
 'Quanto tempo dura uma consulta?': 'Nossas consultas têm duração de aproximadamente uma hora.',
 'Qual a tolerância para atrasos?': 'Temos uma tolerância de até 15 minutos de atraso.',
 'Quais convênios vocês aceitam?': 'Aceitamos Hapvida, SulAmérica, Unimed e Amil.',
 'Vocês atendem particular?': 'Sim! Realizamos atendimentos particulares e por convênio.',
 'Quais são as formas de pagamento?': 'Para consultas particulares, aceitamos Pix e cartão.',
 'Quais especialidades vocês oferecem?': 'Oferecemos Psicologia, Fonoaudiologia, Terapia '
                                         'Ocupacional e Psicopedagogia.',
 'Vocês realizam consultas online?': 'Sim! Oferecemos atendimentos presenciais e on-line.',
 'Como faço para agendar uma consulta?': 'Você pode agendar uma consulta pela opção 1 do nosso '
                                         'menu principal.',
 'Como consulto meu agendamento?': 'Você pode consultar seus agendamentos pela opção 2 do menu '
                                   'principal.',
 'Posso remarcar minha consulta?': 'Claro! Utilize a opção 3 do menu principal para reagendar sua '
                                   'consulta.',
 'Como cancelo minha consulta?': 'Você pode solicitar o cancelamento pela opção 4 do menu '
                                 'principal.',
 'Como recebo o link da consulta online?': 'Você pode consultar as orientações de acesso pela '
                                           'opção 5 do menu principal.',
 'Qual o valor da consulta?': 'Não tenho acesso à tabela de valores neste momento. Essa informação '
                              'precisa ser confirmada com nossa equipe.',
 'Quais documentos preciso levar?': 'A documentação necessária deve ser confirmada com nossa '
                                    'equipe antes da consulta.',
 'Preciso de encaminhamento médico?': 'Essa exigência pode variar conforme o atendimento e o '
                                      'convênio. Recomendamos confirmar com nossa equipe.',
 'Vocês atendem crianças?': 'Sim! A Crescer Bem é uma clínica voltada ao atendimento infantil.',
 'Qual a idade das crianças atendidas?': 'A faixa etária atendida precisa ser confirmada com nossa '
                                         'equipe.',
 'Vocês atendem crianças autistas?': 'Nossa clínica oferece diferentes especialidades voltadas ao '
                                     'desenvolvimento infantil. A equipe poderá orientar sobre o '
                                     'atendimento adequado às necessidades da criança.',
 'Vocês realizam diagnósticos?': 'Essa informação precisa ser confirmada com os profissionais da '
                                 'clínica.',
 'Tem atendimento de emergência?': 'Este canal não realiza atendimentos de emergência. Em uma '
                                   'emergência médica, procure um serviço de urgência ou ligue '
                                   'para o SAMU, no número 192.',
 'Posso acompanhar meu filho durante a consulta?': 'A participação do responsável deve ser '
                                                   'combinada com o profissional responsável pelo '
                                                   'atendimento.',
 'Quanto tempo dura o tratamento?': 'A duração do acompanhamento depende das necessidades '
                                    'individuais da criança e da avaliação do profissional.',
 'Como faço uma reclamação?': 'Sentimos muito caso sua experiência não tenha sido satisfatória. '
                              'Uma reclamação formal precisa ser encaminhada à equipe da clínica.'}

saudacao = {
    "Oi": "Olá! Seja bem-vindo(a) à Crescer Bem!",
    "Olá": "Olá! Seja bem-vindo(a) à Crescer Bem!"
}

catalogo_inicial = {
    "profissionais": [
        {"nome": "Dra. Ana - Psicologia", "especialidade": "Psicologia"},
        {"nome": "Dra. Beatriz - Fonoaudiologia", "especialidade": "Fonoaudiologia"},
        {"nome": "Dr. Carlos - Terapia Ocupacional", "especialidade": "Terapia Ocupacional"},
        {"nome": "Dra. Marina - Psicopedagogia", "especialidade": "Psicopedagogia"}
    ],
    "horarios": [
        "12/12/2026 - 15:20",
        "22/12/2026 - 07:40",
        "28/12/2026 - 08:20",
        "30/12/2026 - 10:00"
    ]
}

dados_iniciais = {
    "faq": faq,
    "agendamentos": [],
    "historico": [],
    "profissionais": catalogo_inicial
}


intencoes = {'saudacao': ['oi',
              'ola',
              'opa',
              'e ai',
              'bom dia',
              'boa tarde',
              'boa noite',
              'oie',
              'oi tudo bem'],
 'como_voce_esta': ['tudo bem', 'como voce esta', 'como vai', 'tudo certo'],
 'resposta_positiva': ['estou bem',
                       'estou otimo',
                       'estou otima',
                       'tudo bem comigo',
                       'estou muito bem'],
 'agradecimento': ['obrigado',
                   'obrigada',
                   'valeu',
                   'agradeco',
                   'muito obrigado',
                   'muito obrigada',
                   'obg'],
 'confirmacao': ['sim', 'isso', 'certo', 'correto', 'ok', 'beleza', 'entendi', 'ta bom'],
 'negacao': ['nao', 'negativo', 'nao quero', 'agora nao', 'nao preciso'],
 'pedido_ajuda': ['preciso de ajuda',
                  'pode me ajudar',
                  'tenho uma duvida',
                  'quero tirar uma duvida',
                  'gostaria de uma informacao',
                  'me ajuda',
                  'tenho duvidas a respeito da minha consulta'],
 'identificacao_atendente': ['quem e voce',
                             'qual seu nome',
                             'voce e um robo',
                             'voce e humano',
                             'estou falando com uma pessoa',
                             'qual e o seu nome',
                             'qual e seu nome',
                             'qual o seu nome',
                             'como voce se chama',
                             'com quem estou falando',
                             'voce e humana',
                             'voce e uma pessoa'],
 'horario_funcionamento': ['horario de funcionamento',
                           'que horas abre',
                           'que horas fecha',
                           'horario da clinica',
                           'quando abre',
                           'quando fecha',
                           'qual o horario de funcionamento'],
 'endereco': ['endereco',
              'localizacao',
              'onde fica',
              'onde voces ficam',
              'como chegar',
              'qual o endereco',
              'qual o endereco da clinica'],
 'duracao_consulta': ['duracao da consulta',
                      'quanto tempo dura',
                      'tempo de consulta',
                      'demora quanto tempo',
                      'duracao media da consulta',
                      'qual a duracao media da consulta'],
 'atraso': ['atraso',
            'atrasado',
            'atrasada',
            'vou me atrasar',
            'chegar atrasado',
            'tolerancia de atraso',
            'tolerancia para atrasos',
            'qual a tolerancia de atraso permitida'],
 'convenios': ['convenio',
               'convenios',
               'plano de saude',
               'hapvida',
               'sulamerica',
               'unimed',
               'amil',
               'quais planos',
               'planos de saude',
               'plano de saude',
               'quais convenios voces aceitam'],
 'particular': ['particular',
                'sem convenio',
                'sem plano',
                'consulta particular',
                'voces atendem particular'],
 'pagamento': ['pagamento',
               'pix',
               'cartao',
               'como pagar',
               'formas de pagamento',
               'quais sao as formas de pagamento'],
 'preco': ['preco',
           'valor da consulta',
           'quanto custa',
           'quanto e a consulta',
           'qual o valor',
           'qual o preco',
           'qual o valor da consulta'],
 'especialidades': ['especialidades',
                    'psicologia',
                    'fonoaudiologia',
                    'terapia ocupacional',
                    'psicopedagogia',
                    'quais profissionais',
                    'quais especialistas',
                    'quais especialidades voces oferecem'],
 'agendamento': ['agendar',
                 'marcar consulta',
                 'marcar uma consulta',
                 'quero uma consulta',
                 'fazer agendamento'],
 'consulta_agendamento': ['minha consulta',
                          'meu agendamento',
                          'consultar agendamento',
                          'ver agendamento',
                          'quando e minha consulta'],
 'reagendamento': ['reagendar',
                   'remarcar',
                   'reagendamento',
                   'mudar horario',
                   'trocar horario',
                   'alterar consulta',
                   'mudar a data'],
 'cancelamento': ['cancelar', 'cancelamento', 'desmarcar', 'desistir da consulta'],
 'reembolso': ['reembolso',
               'estorno',
               'dinheiro de volta',
               'devolucao do dinheiro',
               'se eu cancelar a consulta o dinheiro e reembolsado'],
 'consulta_online': ['online',
                     'on-line',
                     'virtual',
                     'videochamada',
                     'teleconsulta',
                     'consulta pela internet',
                     'voces realizam consultas online'],
 'link_consulta': ['link', 'link da consulta', 'link de acesso', 'como acessar a consulta'],
 'documentos': ['documentos',
                'documentacao',
                'o que levar',
                'quais documentos',
                'quais documentos preciso levar'],
 'encaminhamento': ['encaminhamento',
                    'pedido medico',
                    'solicitacao medica',
                    'encaminhamento medico',
                    'preciso de encaminhamento medico'],
 'atendimento_infantil': ['atende criancas',
                          'atendimento infantil',
                          'atendimento para criancas',
                          'atende meu filho',
                          'atendem criancas',
                          'voces atendem criancas'],
 'idade': ['idade',
           'faixa etaria',
           'idade minima',
           'idade maxima',
           'qual a idade das criancas atendidas'],
 'autismo': ['autismo',
             'autista',
             'tea',
             'neurodivergente',
             'criancas autistas',
             'voces atendem criancas autistas'],
 'diagnostico': ['diagnostico', 'laudo', 'avaliacao diagnostica', 'voces realizam diagnosticos'],
 'acompanhamento': ['acompanhar meu filho',
                    'acompanhar minha filha',
                    'ficar durante a consulta',
                    'entrar na consulta',
                    'acompanhar meu filho durante a consulta',
                    'acompanhar minha filha durante a consulta',
                    'posso acompanhar meu filho durante a consulta'],
 'duracao_tratamento': ['duracao do tratamento',
                        'tempo de tratamento',
                        'quanto tempo de tratamento',
                        'quanto tempo dura o tratamento',
                        'quanto tempo dura um tratamento',
                        'quanto tempo dura o tratamento'],
 'emergencia': ['emergencia',
                'urgencia',
                'nao consegue respirar',
                'desmaiou',
                'convulsao',
                'inconsciente',
                'tem atendimento de emergencia'],
 'reclamacao': ['reclamacao',
                'insatisfeito',
                'insatisfeita',
                'atendimento ruim',
                'nao gostei',
                'quero reclamar',
                'como faco uma reclamacao'],
 'atendente_real': ['atendente humano',
                    'atendente real',
                    'falar com uma pessoa',
                    'falar com a recepcao',
                    'quero falar com um humano'],
 'despedida': ['tchau',
               'ate logo',
               'ate mais',
               'adeus',
               'ate a proxima',
               'nao preciso de mais nada'],
 'voltar': ['voltar', 'menu', 'menu principal', 'voltar ao menu', 'sair', 'encerrar atendimento']}

respostas = {'saudacao': ['Olá! Como posso ajudar você hoje?',
              'Oi! Seja bem-vindo à Crescer Bem. Em que posso ajudar?',
              'Olá! É um prazer atender você. Como posso ajudar?'],
 'como_voce_esta': ['Tudo bem por aqui! E com você?',
                    'Estou disponível para ajudar! Como você está?'],
 'resposta_positiva': ['Que bom saber disso! Como posso ajudar você hoje?',
                       'Fico feliz em saber! Em que posso ajudar?'],
 'agradecimento': ['Por nada! Estou à disposição.',
                   'Imagina! É um prazer ajudar.',
                   'Disponha! Posso ajudar com mais alguma coisa?',
                   'Fico feliz em poder ajudar! Precisa de mais alguma informação?'],
 'confirmacao': ['Certo! Podemos continuar.', 'Combinado! Estou à disposição.'],
 'negacao': ['Tudo bem! Caso precise de algo, estou aqui.',
             'Sem problemas. Posso ajudar com outra informação?'],
 'pedido_ajuda': ['Claro! Pode me contar qual é a sua dúvida.',
                  'Com certeza! Como posso ajudar você?',
                  'Estou aqui para ajudar. Pode me explicar o que precisa?'],
 'identificacao_atendente': ['Meu nome é Rebecca. Sou a assistente virtual da Clínica Crescer Bem, '
                             'não uma pessoa real. Estou aqui para ajudar com informações sobre '
                             'nossos atendimentos.',
                             'Você está falando com Rebecca, a assistente virtual da Clínica '
                             'Crescer Bem. Sou um atendimento automatizado e fico feliz em poder '
                             'ajudar!'],
 'agendamento': ['Claro! Posso direcionar você para o agendamento de uma consulta. Deseja '
                 'continuar?'],
 'consulta_agendamento': ['Posso direcionar você para consultar seus agendamentos. Deseja '
                          'continuar?'],
 'reagendamento': ['Sem problemas! Posso direcionar você para o reagendamento. Deseja continuar?'],
 'cancelamento': ['Entendo. Posso direcionar você para o cancelamento da consulta. Deseja '
                  'continuar?'],
 'link_consulta': ['Posso direcionar você para as orientações de acesso à consulta on-line. Deseja '
                   'continuar?'],
 'atendente_real': ['Entendo! No momento, este canal oferece apenas atendimento virtual. Ainda não '
                    'consigo transferir a conversa para um atendente humano.'],
 'despedida': ['Obrigada pelo contato! Foi um prazer atender você. Até logo!',
               'Fico feliz em poder ajudar! Obrigada pelo contato e até a próxima.'],
 'voltar': ['Certo! Vou retornar ao menu principal. Estou à disposição quando precisar.'],
 'nao_compreendido': ['Desculpe, não consegui compreender sua mensagem. Poderia explicar de outra '
                      'maneira?',
                      'Não consegui identificar sua dúvida. Pode me dar mais detalhes?',
                      'Ainda não tenho uma resposta para essa pergunta. Podemos tentar de outra '
                      'forma?']}
respostas["horario_funcionamento"] = ["Nosso horário de funcionamento é " + faq["Qual o horário de funcionamento?"] + "."]
respostas["endereco"] = ["Nossa clínica fica em " + faq["Qual o endereço da clínica?"] + "."]
respostas['duracao_consulta'] = [faq['Qual a duração média da consulta?']]
respostas["atraso"] = ["Nossa tolerância para atrasos é: " + faq["Qual a tolerancia de atraso permitida?"] + "."]
respostas['convenios'] = [faq['Quais convênios vocês aceitam?']]
respostas['particular'] = [faq['Vocês atendem particular?']]
respostas['pagamento'] = [faq['Quais são as formas de pagamento?']]
respostas['preco'] = [faq['Qual o valor da consulta?']]
respostas['especialidades'] = [faq['Quais especialidades vocês oferecem?']]
respostas['consulta_online'] = [faq['Vocês realizam consultas online?']]
respostas['documentos'] = [faq['Quais documentos preciso levar?']]
respostas['encaminhamento'] = [faq['Preciso de encaminhamento médico?']]
respostas['atendimento_infantil'] = [faq['Vocês atendem crianças?']]
respostas['idade'] = [faq['Qual a idade das crianças atendidas?']]
respostas['autismo'] = [faq['Vocês atendem crianças autistas?']]
respostas['diagnostico'] = [faq['Vocês realizam diagnósticos?']]
respostas['acompanhamento'] = [faq['Posso acompanhar meu filho durante a consulta?']]
respostas['duracao_tratamento'] = [faq['Quanto tempo dura o tratamento?']]
respostas['emergencia'] = [faq['Tem atendimento de emergência?']]
respostas['reclamacao'] = [faq['Como faço uma reclamação?']]
respostas["reembolso"] = [faq["Se eu cancelar a consulta o dinheiro é reembolsado?"] + ". As condições e os prazos precisam ser confirmados com nossa equipe."]

operacoes_atendimento = {
    "agendamento": "1", "consulta_agendamento": "2", "reagendamento": "3",
    "cancelamento": "4", "link_consulta": "5"
}


substituicoes = {
    "á": "a", "à": "a", "â": "a", "ã": "a", "ä": "a",
    "é": "e", "è": "e", "ê": "e", "ë": "e",
    "í": "i", "ì": "i", "î": "i", "ï": "i",
    "ó": "o", "ò": "o", "ô": "o", "õ": "o", "ö": "o",
    "ú": "u", "ù": "u", "û": "u", "ü": "u", "ç": "c"
}
