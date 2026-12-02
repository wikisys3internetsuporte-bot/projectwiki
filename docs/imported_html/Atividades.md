# Atividades

Skip to main contentSkip to navigation[![](e3d5da0590b89ea0dca29e7646f8336a.jpg)](Incio.html)[WIKI SYS3](Incio.html)* [Início](Incio.html)
* [Atendimento Telefônico](Atendimento%20Telefnico.html)
* [Atualização de Cadastros](Atualizao%20de%20Cadastros.html)
* [Ramais](Ramais.html)
* [Atendimento Presencial](Atendimento%20Presencial.html)
* [Atendimento Chatmix](Atendimento%20Chatmix.html)
* [Chatmix](Chatmix.html)
* [Mudança de Plano](Mudana%20de%20Plano.html)
* [Cadastro](Cadastro.html)
* [Metas](Metas.html)
* [Prédios com CDOI](Prdios%20com%20CDOI.html)
* [Contrato](Contrato.html)
* [Ocorrência](Ocorrncia.html)
* [Confirmação Ocorrência](Confirmao%20Ocorrncia%20.html)
* [Ativação de ONU](Ativao%20de%20ONU.html)
* [Promessa de Pagamento](Promessa%20de%20Pagamento.html)
* [URA](URA.html)
* [Segundo ponto](Segundo%20ponto.html)
* [Trello](Trello.html)
* [Discord - Call Center](Discord%20-%20Call%20Center.html)
* [Informações N2](Informaes%20N2.html)
	+ [Testes Realizados por N2](Testes%20Realizados%20por%20N2.html)
	+ [Informações Principais de configurações de roteador](Informaes%20Principais%20de%20configuraes%20de%20roteador.html)
	+ [Links e Monitoramento](Links%20e%20Monitoramento.html)
	+ [Documentação – Planilha de Análise de Oscilações](Documentao%20%20Planilha%20de%20Anlise%20de%20Oscilaes.html)
* [Condomínio](Condomnio.html)
* [Cronograma de Atendimento da Retenção](Cronograma%20de%20Atendimento%20da%20Reteno.html)
* [Informações Técnicas](Informaes%20Tcnicas.html)
* [Modelos e Valores](Modelos%20e%20Valores.html)
* [Transferência Externa](Transferncia%20Externa.html)
* [Atividades](Atividades.html)
* [Qualidade de Serviço - Pesquisa](Qualidade%20de%20Servio%20-%20Pesquisa.html)
[![](e3d5da0590b89ea0dca29e7646f8336a.jpg)WIKI SYS3](Incio.html)# Atividades

Nesta página serão descritas e organizadas as atividades diárias do suporte com fluxos de atendimentos. 

OFFLINE

1. Perguntar se há alguma luz vermelha nos equipamentos;
2. Retirar os equipamentos da tomada, esperar 30 segundos e ligar novamente;
3. Verificar se cabos estão bem encaixados no roteador (se for ONT, não pode mexer no cabo de fibra para que não haja danos;
4. Abrir chamado na página de [ocorrências](Ocorrncia.html) para registro ou encaminhamento aos técnicos.

  
OSCILAÇÕES

Nesse tipo de chamado, precisa ser feita uma sondagem com o cliente, pois se trata de algo mais complicado. 

1. Verificar se o problema ocorre em todos os aparelhos do cliente conectados na internet, ou em todos os serviços;
2. Sendo sim ou não, verifica se as configurações no roteador estão todas corretas:


	1. Configurações do canal e da largura de canal do wi-fi, tanto na rede 2.4GHz quanto na 5GHz;
	2. Verificar se MTU no roteador está de acordo com o padrão do mesmo;
	3. Verificar se IPV6 está endereçado tanto na parte de IPV6 WAN e IPV6 LAN (mais para os roteadores TPLink);
	4. Reiniciar o roteador no próprio sistema para limpar o cache e estabelecer as configurações e encerrar a sessão Radius SGP para que o SGP consulte uma nova sessão o concentrador.

Geralmente, realizando esse passo a passo, a conexão normaliza, mas caso não normalize, abrir chamado em [ocorrências](Ocorrncia.html) e encaminhar a ordem de serviço ao técnico.

PROBLEMAS COM JOGOS 

Esse tipo de atendimento, muitas vezes é escalonado para o pessoal de suporte nível 3, pois geralmente, o que ocorre é problema referente à rota do jogo, nos links de trânsito.

São realizados os seguintes passos:

1. Verificar MTU;
2. Reiniciar equipamento e encerrar sessão;
3. Testar se há problema no aparelho do cliente, sendo console ou computador:


	1. Verificar se o aparelho é via wifi ou via cabo de rede;
	2. Realizar teste de ping do roteador para o aparelho;
4. Atribuindo DNSs públicos para a internet, forçando uma outra rota;
5. Em caso de passar o suporte para o suporte nível 3, é importante realizar testes de ping e de traceroute para analisarem.
6. Abrir chamado na página de [ocorrências](Ocorrncia.html) para registro ou encaminhamento aos técnicos.
PROBLEMAS COM PÁGINAS

Os problemas com páginas são parecidos com problemas com jogos. Todos os testes relatados acima também podem ser realizados nesse tipo de suporte, não sendo necessário realizar o ping do roteador para o aparelho do cliente.

Antes de escalonar para o suporte nível 4 caso não seja resolvido, é necessário realizar os testes de ping e traceroute para o link informado pelo cliente e também realizar um testes de IPV6, dependendo do caso;

TROCA DE ID DA REDE E TROCA DE SENHA

Esses procedimentos são feitos apenas por ligação telefônica, com o titular do plano, por segurança.

1. Acessar e logar no roteador;
2. Ir na opção de wi-fi e também na opção wi-fi>segurança;
3. Substituir nomes da rede ou substituir senha.
4. Abrir chamado na página de [ocorrências](Ocorrncia.html) para registro.

OBS: Alguns modelos não mostram a senha que está configurada, então é preciso estar atento. A dica é anotar essa senha em algum bloco de notas antes de colocar no roteador. 

Em alguns casos, não conseguimos ter acesso remoto ao roteador, então abrimos o chamado para visita técnica para esse procedimento ser feito lá e eles ativarem o acesso remoto.

TROCA DE TITULARIDADE

Esse procedimento é feito apenas com o titular antigo e o novo do plano por ligação telefônica.

1. Titular antigo entra em contato e confirmamos o CPF e a data de nascimento com ele, se houve necessidade confirmamos mais alguns dados;
2. Entramos em contato com o novo titular do plano e fazemos o cadastro:


	1. Enviar a ficha de cadastro para o mesmo;
	2. Fazer o cadastro, com o cliente passando os dados por ligação;
3. Fazer a troca de titularidade na opção de alterar titular;
4. Fazer a troca do login PPPOE no roteador e depois trocar no cadastro do cliente no sistema;
5. Abrir chamado na página de [ocorrências](Ocorrncia.html) para registro.
MUDANÇA DE PLANO E TROCA DE EQUIPAMENTOS

Geralmente, a troca de equipamento pode estar atrelada à mudança do plano. Depende muito de alguns fatores como por exemplo:

* Troca de plano de 50 MB para planos a partir de 100 MB;
* Equipamentos antigos, como as ONTs Nokia e Huawei;

Alguns fatores podem influenciar na troca de equipamento mesmo sem mudança de plano, como:

* Atualização de firmware que não pode ser feita remotamente;
* Equipamentos antigos também;

Segue o passo a passo:

1. Contato e confirmação dos dados do cliente por ligação telefônica;
2. Calcular proporcional da mensalidade, se houver necessidade;
3. Confirmar agendamento de troca de equipamento se houver necessidade;
4. Registrar chamados em [ocorrências](Ocorrncia.html);
TRANSFERÊNCIA EXTERNA E INTERNA

Ambos os serviços possuem um custo. A transferência externa, que é a mudança de endereço do cliente para outro local, tem uma taxa de R$ 50,00 para ser realizada. Já a transferência interna, que seria a mudança do equipamento apenas para um outro local dentro da própria casa, tem uma taxa de R$ 40,00. De qualquer forma, o pagamento é feito no ato do serviço ao técnico, podendo ser à vista, no pix ou no cartão, crédito ou débito.

Segue o passo a passo:

1. Contato e confirmação dos dados do cliente por ligação telefônica;
2. Em caso de transferência externa, confirmar o endereço novo, com nome da rua, número, ponto de referência e o complemento (sendo prédio, confirmar se é bloco único ou não, e o apartamento);
3. Confirmar a forma de pagamento da taxa;
4. Abrir chamado na página de [ocorrências](Ocorrncia.html) para registro e para encaminhamento de ordem de serviço.
PROMESSA DE PAGAMENTO

A regra da promessa, também chamado de desbloqueio por confiança, é que após 10 dias da data de vencimento, a velocidade do cliente é reduzida, caso ele não tenha pago a mensalidade. 

O cliente tem direito a uma promessa de pagamento por parcela, de até 120h, para providenciar o pagamento dessa mensalidade, com os juros. Caso ele não pague e a redução ocorra novamente, só pode desbloquear mediante comprovante de pagamento da parcela.

Funciona da seguinte forma:

1. Cliente entra em contato por ligação ou whatsapp;
2. É confirmado os dados do titular;
3. Realizado o procedimento de acordo com a página de [promessas de pagamento](Promessa%20de%20Pagamento.html);
4. Abrir chamado na página de [ocorrências](Ocorrncia.html) para registro.
SUPORTE OUTROS

Esse tipo de chamado é tudo relacionado ao suporte que não se encaixa aos demais procedimentos citados. Um exemplo seria uma configuração específica no roteador que o cliente solicita, como criar um bloqueio de controle parental, ou deixa apenas a rede wi-fi desativada por um tempo.

FINANCEIRO OUTROS

Esse tipo de procedimento seria tudo que é relacionado ao financeiro que não se aplica aos demais chamados. Um exemplo disso, seria uma dúvida que o cliente quisesse tirar a respeito de uma parcela, ou o envio dos links do aplicativo ou da central do assinante.

CABO UTP

Muitas vezes um cliente entra em contato e solicita um cabo para conectar algum aparelho que ele tenha em casa, como uma TV, console ou computador. Nossa política de cabos é a seguinte: Até 5 metros, nós disponibilizamos o cabo de forma comodato ao cliente, que seria recolhido em caso de cancelamento, junto com os demais equipamentos numa retirada. Passando dos 5 metros, o cabo é vendido ao cliente por R$ 2,50 por metro e também mais R$ 0,50 de cada conector.

SINAL ALTO

Algumas vezes o sinal de fibra ótica pode ficar com alteração por conta de uma atenuação em alguma parte do cabo de fibra, ou alguma outra anomalia no equipamento. Quando isso ocorre, muitas vezes, agendamos uma visita técnica para realizar a manutenção. 

Devido a essa atenuação, muitas vezes podem ocorrer problemas de lentidão ou oscilações na conexão do cliente, chegando até a ficar offline.

  
TROCA DE DATA DE VENCIMENTO

Ao realizar a troca de data de vencimento, a primeira parcela depois dessa troca é sempre um proporcional. O cliente paga no vencimento o que foi disponibilizado a ele durante um mês, ou seja, é pós-pago. 

Caso haja uma mudança de data de vencimento, a diferença sempre é cobrada.

Passo a passo para troca de data de vencimento:

1. Contato e confirmação dos dados do cliente por ligação telefônica;
2. Informar datas disponíveis e realizar o cálculo proporcional;
3. Ao finalizar, informar no grupo do "Keep-exclusão", a parcela já gerada, se houver uma com mais de 6 dias de diferença;
4. Gerar uma parcela manual com o valor proporcional calculado
5. Abrir chamado na página de [ocorrências](Ocorrncia.html) para registro.
  
  
