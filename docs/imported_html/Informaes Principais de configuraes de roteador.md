# Informaes Principais de configuraes de roteador

Skip to main contentSkip to navigation[![](....../assets/images/imported/e3d5da0590b89ea0dca29e7646f8336a.jpg](Incio.md)[WIKI SYS3](Incio.md)* [Início](Incio.md)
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
[![](....../assets/images/imported/e3d5da0590b89ea0dca29e7646f8336a.jpgWIKI SYS3](Incio.md)# Informações Principais de configurações de roteador

### Configurações de Wi-Fi no Roteador: Segurança Wi-Fi

Segurança Wi-Fi e Versões de Criptografia

* WEP (Wired Equivalent Privacy): Foi uma das primeiras formas de segurança para redes Wi-Fi, mas atualmente é considerada obsoleta devido às suas vulnerabilidades. Não é recomendado usar WEP em nenhuma situação, pois pode ser facilmente comprometido.
* WPA (Wi-Fi Protected Access): Introduzida como uma melhoria para o WEP, a WPA usou o protocolo TKIP (Temporal Key Integrity Protocol). Embora tenha sido um avanço, a WPA também é considerada insegura atualmente, pois também pode ser quebrada com técnicas modernas.
* WPA2 (Wi-Fi Protected Access II): O WPA2 substitui o TKIP por AES (Advanced Encryption Standard), proporcionando uma segurança significativamente maior. Ainda é amplamente utilizado e considerado seguro, especialmente na configuração WPA2-PSK (Pre-Shared Key) para redes domésticas.
* WPA3: A versão mais recente do protocolo de segurança Wi-Fi, que oferece criptografia mais forte, proteção melhorada contra ataques de força bruta e outros recursos de segurança avançados. O WPA3 é recomendado sempre que disponível, pois fornece a melhor proteção atualmente.

Configuração Utilizada pela Empresa Hoje, na empresa, utilizamos a configuração WPA/WPA2, TKIP/AES, pois é o que a maioria dos dispositivos dos clientes consegue suportar. Alguns clientes ainda possuem dispositivos antigos e muitos não utilizam aparelhos muito recentes, o que torna essa configuração a mais compatível e funcional para a maioria dos casos.

WPS (Wi-Fi Protected Setup)

* O que é WPS? O WPS é um recurso que permite conectar dispositivos à rede Wi-Fi sem precisar inserir manualmente a senha. Pode ser utilizado por meio de um botão no roteador ou inserindo um PIN.
* Segurança do WPS: Embora seja conveniente, o WPS possui algumas vulnerabilidades de segurança, especialmente se o método de PIN for usado, pois pode ser suscetível a ataques de força bruta. Para máxima segurança, recomenda-se desativar o WPS, a menos que seja absolutamente necessário.

### Outras Configurações de Roteador: UPnP, DMZ e MTU

* UPnP (Universal Plug and Play):


	+ O que é? UPnP permite que dispositivos na rede se conectem e comuniquem automaticamente, facilitando a configuração de dispositivos como consoles de jogos, câmeras IP, e dispositivos IoT.
	+ Segurança: Hoje, essa opção é ativada no roteador para permitir ao cliente uma maior disponibilidade de portas liberadas, garantindo uma melhor conexão e facilidade de uso com diversos dispositivos.
* DMZ (Demilitarized Zone):


	+ O que é? A DMZ é uma configuração que coloca um dispositivo fora da proteção usual do firewall do roteador, expondo-o diretamente à internet. Geralmente é usada para dispositivos que precisam de acesso irrestrito à internet, como servidores de jogos.
	+ Segurança: A opção de DMZ é desmarcada, pois pode ser arriscada, expondo o dispositivo a potenciais ataques. Uma alternativa mais segura seria utilizar o encaminhamento de portas (port forwarding), que permite especificar quais portas devem ser abertas, em vez de expor o dispositivo completamente.
* MTU (Maximum Transmission Unit):


	+ O que é? O MTU define o tamanho máximo dos pacotes de dados que podem ser transmitidos através da rede. Configurar o MTU corretamente pode otimizar o desempenho da rede, reduzindo a fragmentação de pacotes e melhorando a eficiência de transferência de dados.
	+ Configuração: O valor padrão utilizado pelos nossos roteadores é de 1492 bytes para dispositivos Intelbras, enquanto para TP-Link e Mercusys, utilizamos 1480 bytes. Ajustar o MTU pode ser necessário em situações específicas para melhorar a conectividade, especialmente em redes que utilizam VPNs ou possuem alta latência.

  
  
  
