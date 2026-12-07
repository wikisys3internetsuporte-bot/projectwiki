# Testes Realizados por N2

Skip to main contentSkip to navigation[![](../assets/images/imported/e3d5da0590b89ea0dca29e7646f8336a.jpg)](Incio.md)[WIKI SYS3](Incio.md)* [Início](Incio.md)
* [Atendimento Telefônico](Atendimento Telefnico.md)
* [Atualização de Cadastros](Atualizao de Cadastros.md)
* [Ramais](Ramais.md)
* [Atendimento Presencial](Atendimento Presencial.md)
* [Atendimento Chatmix](Atendimento Chatmix.md)
* [Chatmix](Chatmix.md)
* [Mudança de Plano](Mudana de Plano.md)
* [Cadastro](Cadastro.md)
* [Metas](Metas.md)
* [Prédios com CDOI](Prdios com CDOI.md)
* [Contrato](Contrato.md)
* [Ocorrência](Ocorrncia.md)
* [Confirmação Ocorrência](Confirmao Ocorrncia.md)
* [Ativação de ONU](Ativao de ONU.md)
* [Promessa de Pagamento](Promessa de Pagamento.md)
* [URA](URA.md)
* [Segundo ponto](Segundo ponto.md)
* [Trello](Trello.md)
* [Discord - Call Center](Discord - Call Center.md)
* [Informações N2](Informaes N2.md)
	+ [Testes Realizados por N2](Testes Realizados por N2.md)
	+ [Informações Principais de configurações de roteador](Informaes Principais de configuraes de roteador.md)
	+ [Links e Monitoramento](Links e Monitoramento.md)
	+ [Documentação – Planilha de Análise de Oscilações](Documentao  Planilha de Anlise de Oscilaes.md)
* [Condomínio](Condomnio.md)
* [Cronograma de Atendimento da Retenção](Cronograma de Atendimento da Reteno.md)
* [Informações Técnicas](Informaes Tcnicas.md)
* [Modelos e Valores](Modelos e Valores.md)
* [Transferência Externa](Transferncia Externa.md)
* [Atividades](Atividades.md)
* [Qualidade de Serviço - Pesquisa](Qualidade de Servio - Pesquisa.md)
[![](../assets/images/imported/e3d5da0590b89ea0dca29e7646f8336a.jpg)WIKI SYS3](Incio.md)# Testes Realizados por N2

### Introdução

Para diagnosticar problemas de conectividade na rede, os comandos ping e tracert são ferramentas essenciais. Ambos ajudam a identificar a qualidade da conexão e a rota que os dados percorrem entre o seu dispositivo e um destino específico na rede. Este documento descreve como utilizar esses comandos no Prompt de Comando do Windows.

### 1. Comando ping

O que é o ping?

O ping é um comando usado para testar a conectividade entre dois dispositivos em uma rede. Ele envia pacotes de dados para o endereço de destino especificado e mede o tempo que leva para receber uma resposta. O comando também verifica se há perda de pacotes durante a transmissão.

Sintaxe Básica

* [endereço]: Pode ser um nome de domínio (por exemplo, www.exemplo.com) ou um endereço IP (por exemplo, 192.168.1.1).

  
../assets/images/imported/../assets/images/imported/![](../assets/images/imported/Testes Realizados por /assets/images/imported//assets/images/imported//assets/images/imported/N2/f7a44819effbc97ae1ed9c506822428f.jpg)Exemplos de Uso

Ping simples:

* Envia 4 pacotes para o destino e exibe o tempo de resposta.

  
../assets/images/imported/../assets/images/imported/![](../assets/images/imported/Testes Realizados por /assets/images/imported//assets/images/imported//assets/images/imported/N2/89c4abdfa81ffc7f6ee050c441a1ed6a.jpg)### 2. Comando tracert

O que é o tracert?

O tracert (abreviação de traceroute) é um comando que rastreia a rota que os pacotes de dados percorrem desde o seu dispositivo até um destino específico na rede. Ele identifica cada hop (roteador ou servidor intermediário) e mede o tempo que os pacotes levam para chegar a cada um desses hops.

Sintaxe Básica

* [endereço]: Pode ser um nome de domínio (por exemplo, www.exemplo.com) ou um endereço IP (por exemplo, 192.168.1.1).
../assets/images/imported/../assets/images/imported/![](../assets/images/imported/Testes Realizados por /assets/images/imported//assets/images/imported//assets/images/imported/N2/06c90e32fb045e75b2c9e71769cfc33a.jpg)Exemplos de Uso

Tracert simples:

* Exibe o caminho completo até o destino, mostrando cada hop.
../assets/images/imported/../assets/images/imported/![](../assets/images/imported/Testes Realizados por /assets/images/imported//assets/images/imported//assets/images/imported/N2/84e43254e048b87db04b9b5b3dcd3daf.jpg)## Identificação e Escalonamento de Problemas de Rota de IP

### O que é um Endereço IP?

Um endereço IP (Internet Protocol) é um identificador único atribuído a cada dispositivo conectado à internet ou a uma rede local. Ele permite que as informações sejam enviadas e recebidas entre dispositivos na rede. Os endereços IP podem ser dinâmicos (mudam a cada conexão) ou estáticos (permanecem os mesmos).

### Por Que Identificar o IP de Origem?

Identificar o IP de origem de um cliente é crucial para diagnosticar problemas de conectividade, realizar testes de rede e garantir que o tráfego esteja vindo de uma fonte legítima. Esses diagnósticos ajudam a solucionar problemas como:

* Conectividade Intermitente: Identificar se o IP do cliente está dentro do intervalo esperado.
* Bloqueio de Acesso: Verificar se o IP está sendo bloqueado por firewalls ou outras configurações de segurança.
* Diagnóstico de Latência: Analisar a rota que o tráfego está seguindo para identificar gargalos.

### Métodos para Identificar o IP de Origem

Para identificar o IP de origem de um cliente, diversos métodos podem ser empregados, cada um com sua utilidade específica dependendo do contexto:

Usando Serviços Online

Se o cliente está acessando a rede através de um roteador ou gateway, o IP visível externamente pode ser diferente do IP interno da rede local. Para identificar o IP externo:

* Serviços de IP Público: O cliente pode acessar sites como [WhatIsMyIP.com](https://www.whatismyip.com) ou [IPinfo.io](https://ipinfo.io) para visualizar seu endereço IP público.
* Logs de Servidor: Se o cliente se conecta a um serviço específico, os logs do servidor frequentemente registram o IP de origem.
* Ferramentas de Diagnóstico: Ferramentas como traceroute ou ping podem ser usadas para verificar o caminho que o tráfego está percorrendo até o destino, ajudando a identificar o IP de origem.

### Coleta de Evidências com Testes de Rede

A realização de testes de rede, como ping e tracert, é essencial para identificar e documentar problemas de conectividade em um ambiente de rede. Esses testes são fundamentais para coletar evidências de problemas que possam estar ocorrendo ao longo da rota de IP de um cliente específico.

* Teste de Ping: Permite verificar a disponibilidade de um host na rede e medir o tempo que os pacotes de dados levam para viajar até o destino e retornar.
* Teste de Tracert: Mapeia o caminho que os pacotes percorrem até o destino, revelando todos os "saltos" intermediários que ocorrem ao longo da rota.

### Escalonamento para Suporte de Nível 3

Os resultados desses testes são essenciais para o diagnóstico inicial, mas quando um problema complexo é identificado, o processo de escalonamento se torna necessário. Após a coleta das evidências, o caso é escalonado para a equipe de suporte de Nível 3, onde:

* Análise Avançada: A equipe de Nível 3 revisa os resultados detalhados dos testes, identificando os pontos exatos onde o problema ocorre ao longo da rota de IP.
* Solicitações e Alterações: Com base nessa análise, a equipe de Nível 3 pode realizar solicitações específicas, como ajustes de roteamento, mudanças de configuração de rede, ou até mesmo coordenação com outras equipes de TI ou ISPs (Provedores de Serviços de Internet) para resolver o problema.

### Exemplos Práticos

Aqui estão alguns exemplos de como esses procedimentos podem ser aplicados:

* Caso de Bloqueio: Um cliente relata que não consegue acessar um recurso. Verificar o IP de origem e compará-lo com as regras de firewall pode revelar um bloqueio inadvertido.
* Conectividade Reduzida: Se um cliente relata lentidão, identificar o IP de origem e realizar um traceroute pode mostrar onde a conexão está enfrentando problemas.

  
  
  
