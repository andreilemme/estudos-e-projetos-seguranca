# Projeto de infraestrutura de rede hospitalar multissede

> Projeto acadêmico da FATEC Americana (Metodologia de Projeto de Redes de
> Computadores), em grupo: Andrei Leme de Alvarenga, Júlia Hijano e Abner Gardino.
> Cenário fictício: hospital central e unidades regionais. Endereços IP são
> privados de projeto e o orçamento é estimativa acadêmica.
>
> Leitura para SOC: segmentação e microsegmentação de dispositivos médicos
> (IoMT), VLANs, QoS para VoIP e SD-WAN com IPsec são a base de rede que um
> SOC monitora; entender o projeto ajuda a ler o alerta no contexto certo.

---

**Hospital Central (São Paulo) e Unidades Regionais (Campinas, Sorocaba e Jundiaí)**

Curso Superior de Tecnologia em Segurança da Informação | Disciplina: Metodologia de Projeto de Redes de Computadores

Ano: 2026

**Integrantes:** Andrei Leme de Alvarenga, Júlia Hijano e Abner Gardino

### 1. RESUMO EXECUTIVO

O presente projeto propõe a concepção, o dimensionamento e o planejamento da infraestrutura de comunicação de dados, voz e segurança lógica para uma instituição privada da área da saúde de alta complexidade. A topologia contempla um Hospital Central situado na cidade de São Paulo (composto por pavimento térreo e mais dois andares, abrigando o Data Center corporativo) e três unidades regionais de atendimento localizadas em Campinas (térreo e um andar), Sorocaba (térreo único) e Jundiaí (térreo único). A infraestrutura predial e as tubulações secas encontram-se previamente construídas, concentrando-se este projeto no provimento integral da arquitetura lógica e dos ativos de rede necessários à operação contínua.

A concepção fundamenta-se estritamente na metodologia *Top-Down Network Design*, articulada em quatro etapas sequenciais: análise de requisitos, projeto lógico, projeto físico e planejamento de testes/implantação. Uma rigorosa **análise de resiliência hospitalar** orientou a eliminação sistemática de pontos únicos de falha, viabilizada pela redundância de links de Internet via SD-WAN híbrida, cluster de segurança de borda em Alta Disponibilidade (HA Ativo/Passivo) e comutação de núcleo em malha redundante com protocolos de primeiro salto. A solução centraliza no Data Center da sede os serviços corporativos críticos (Prontuário Eletrônico do Paciente - PEP/HIS, Sistema de Comunicação e Arquivamento de Imagens - PACS, PABX IP e diretório corporativo), enquanto provê autonomia de distribuição local, isolamento rígido de equipamentos biomédicos (IoMT) e suporte a uma expansão de pelo menos 10% sobre os 390 pontos nominais atuais.

| Localidade | Pontos Nominais | Pavimentos | Áreas e Serviços Principais |
|---|---|---|---|
| **Hospital Central (São Paulo)** | 180 | Térreo + 2 | Data Center, TI, Diretoria, Monitoramento/CFTV, PA, Consultórios, Farmácia, Imagem |
| **Unidade Campinas** | 90 | Térreo + 1 | Recepção, Laboratório, Coleta, Diagnóstico por Imagem, Consultórios, Enfermagem, Administração |
| **Unidade Sorocaba** | 70 | Térreo | Recepção, Consultórios, Enfermagem, Farmácia, Administração |
| **Unidade Jundiaí** | 50 | Térreo | Recepção, Consultórios, Sala de Procedimentos, Administração |

### 2. OBJETIVOS

#### 2.1 Objetivo Geral

Projetar e planejar uma infraestrutura de rede corporativa e assistencial escalável, resiliente, segura e gerenciável para interligar o Hospital Central e as três unidades regionais, assegurando acesso ininterrupto e controlado aos sistemas hospitalares vitais, Internet redundante, intranet, telefonia IP, videovigilância e rede sem fio gerenciada centralmente.

#### 2.2 Objetivos Específicos

- Conceber topologia hierárquica modular de três camadas (Núcleo, Distribuição e Acesso), eliminando laços lógicos e otimizando a convergência com protocolos de árvore de espalhamento rápidos (MSTP/RPVST+).
- Estruturar plano de endereçamento IPv4 não desperdiçador e sumarizável por localidade através de Máscaras de Sub-rede de Comprimento Variável (VLSM).
- Implementar segmentação lógica estrita por VLANs, isolando tráfego administrativo, assistencial, equipamentos médicos (IoMT), telefonia VoIP, câmeras CFTV e rede pública de visitantes.
- Centralizar os serviços de missão crítica no Data Center de São Paulo e prover interconexão WAN resiliente via SD-WAN híbrida com failover determinístico.
- Projetar rede sem fio corporativa (Wi-Fi 6) com autenticação segura 802.1X/WPA3-Enterprise e portal de visitantes isolado, gerenciada centralmente via WLC redundante.
- Garantir reserva técnica para absorver expansão mínima de 10% dos pontos cabeados e permitir a integração escalável de futuras filiais ambulatoriais.
- Definir plano de monitoramento integrado com plataformas NMS e SIEM, cronograma de execução em 10 fases e orçamento referencial focado em TCO (CAPEX/OPEX).

### 3. ANÁLISE DOS REQUISITOS (FASE 1)

#### 3.1 Requisitos Funcionais

| ID | Requisito Funcional | Descrição Técnica da Necessidade |
|---|---|---|
| **RF-01** | **Conectividade Corporativa** | Usuários autorizados em qualquer filial devem acessar Internet, e-mail, prontuário eletrônico e intranet sob controle de políticas de acesso. |
| **RF-02** | **Serviços Centralizados** | Servidores vitais de banco de dados, PEP/HIS, PACS, AD/DNS e segurança devem operar no Data Center da capital. |
| **RF-03** | **Telefonia VoIP Unificada** | Interconexão telefônica digital entre todas as salas e filiais via protocolo SIP com Call Manager centralizado no Data Center. |
| **RF-04** | **WLAN Corporativa e Visitantes** | Provisão de Wi-Fi para médicos, dispositivos assistenciais e visitantes, mantendo a rede de convidados totalmente segregada da LAN interna. |
| **RF-05** | **CFTV IP Integrado** | Todas as filiais devem possuir câmeras de segurança IP com monitoramento e gravação acessíveis a partir da sala central no 2º andar de SP. |
| **RF-06** | **Gerência e Monitoramento** | Emprego de duas soluções especializadas para acompanhar a saúde dos ativos (NMS) e analisar eventos de segurança (SIEM). |
| **RF-07** | **Defesa Perimetral e Microssegmentação** | Proteção de borda com NGFW, IPS/IDS ativo e restrição estrita de equipamentos médicos invasivos/diagnósticos a servidores autorizados. |
| **RF-08** | **Escalabilidade de Pontos** | Dimensionamento de portas ativas em switches e capacidade de roteamento para suportar acréscimo mínimo de 10% de pontos físicos. |

#### 3.2 Requisitos Não Funcionais

- **Disponibilidade (99,99%):** Tolerância a falhas garantida por redundância física e lógica nos circuitos WAN, switches de núcleo e firewalls.
- **Desempenho e Vazão:** Enlaces ópticos de 10 Gbps no backbone vertical e aplicação de Quality of Service (QoS) para assegurar baixa latência (< 30 ms) e jitter mínimo (< 10 ms) na telefonia VoIP.
- **Segurança da Informação e LGPD:** Conformidade com padrões de privacidade médica, encriptação AES-256 em trânsito WAN e isolamento de tráfego por VLANs.
- **Gerenciabilidade:** Padronização de protocolos de gerência segura (SNMPv3, SSHv2, Syslog sobre TLS) e autenticação centralizada via protocolo TACACS+/RADIUS.

### 4. PROJETO LÓGICO DA REDE (FASE 2)

A camada lógica estrutura o isolamento funcional da organização em domínios de broadcast independentes, reduzindo vulnerabilidades de movimentação lateral e priorizando aplicações de suporte à vida. A topologia WAN emprega SD-WAN híbrida, garantindo que o tráfego das filiais seja encaminhado preferencialmente por enlaces de alta disponibilidade e comutado pelo cluster de borda.

#### 4.1 Topologia Lógica WAN e Núcleo Corporativo

A Figura 4.1 ilustra a malha de comunicação WAN interligando as unidades de Campinas, Sorocaba e Jundiaí ao Data Center do Hospital Central em São Paulo. Cada localidade conta com terminação de dois provedores de Internet independentes (ISP 1 e ISP 2) gerenciados por appliances de SD-WAN com failover automático e criptografia IPsec AES-256.

[ NUVEM WAN HÍBRIDA MULTISSEDE ]
                       +----------------------------------------------------+
                       |  Link 1: Fibra Óptica Corporativa (SLA 99,95%)     |
                       |  Link 2: Banda Larga Dedicada Backup (ISP 2)       |
                       |  Túneis IPsec AES-256 Dinâmicos sob SD-WAN Mesh    |
                       +----------------------------------------------------+
                              /                  |                  \
                             /                   |                   \
       +--------------------+  +--------------------+  +--------------------+
       |  UNIDADE CAMPINAS  |  |  UNIDADE SOROCABA  |  |  UNIDADE JUNDIAÍ   |
       |   (10.20.0.0/16)   |  |   (10.30.0.0/16)   |  |   (10.40.0.0/16)   |
       |  SD-WAN Edge L3/L2 |  |  SD-WAN Edge L3/L2 |  |  SD-WAN Edge L3/L2 |
       +---------+----------+  +---------+----------+  +---------+----------+
                 \                       |                       /
                  \                      |                      /
       +-----------v---------------------v----------------------v-----------+
       |             HOSPITAL CENTRAL - SÃO PAULO (SEDE / DATA CENTER)      |
       |                              (10.10.0.0/16)                        |
       |                                                                    |
       |            +-------------------------------------------+           |
       |            |    CLUSTER NGFW BORDA (HA ATIVO/PASSIVO)  |           |
       |            +---------------------+---------------------+           |
       |                                  | 2x 10GbE LACP (Trunk)           |
       |            +---------------------v---------------------+           |
       |            |      SWITCHES CORE L3 (STACK VIRTUAL)     |           |
       |            +----+----------------+----------------+----+           |
       |                 |                |                |                |
       |    +------------v---+     +------v---------+     +-v-----------+   |
       |    |  DATA CENTER   |     | WLC GERÊNCIA   |     | DISTRIBUIÇÃO|   |
       |    | (VLAN 90 / DC) |     | (WLAN CENTRAL) |     | ANDARES SP  |   |
       |    +----------------+     +----------------+     +-------------+   |
       +--------------------------------------------------------------------+

**Figura 4.1:** Diagrama lógico de interconexão WAN multissede e núcleo corporativo redundante.

#### 4.2 Matriz de Segmentação Lógica e Microsegmentação (IoMT)

A arquitetura de segurança interna segue a filosofia *Zero Trust*. O tráfego de dispositivos biomédicos (VLAN 30) é confinado em microzonas: eles não possuem visibilidade nem comunicação com redes de computadores administrativos (VLAN 10), colaboradores assistenciais (VLAN 20) ou visitantes (VLAN 70). Toda e qualquer emissão de pacotes hospitalares tem como destino único os servidores de aplicação PACS/HIS autorizados no Data Center via portas estritas (como TCP 104 para DICOM e TCP 2575 para HL7), submetidos à inspeção contínua de anomalias pelo NGFW.

+------------------------------------------+
                      |         CORE SWITCH L3 / NGFW HA         |
                      |   Roteamento Inter-VLAN e Filtros ACL    |
                      +---+--------+--------+--------+--------+--+
                          |        |        |        |        |
         +----------------+        |        |        |        +---------------+
         |                         |        |        |                        |
+--------v---------+      +--------v--+  +--v-----+  +--------v--------+   +--v---------------+
|     VLAN 10      |      |  VLAN 20  |  |VLAN 40 |  |     VLAN 30     |   |     VLAN 70      |
|  ADMINISTRAÇÃO   |      |ASSISTÊNCIA|  |  VoIP  |  |   IoMT MÉDICA   |   | Wi-Fi VISITANTES |
+--------+---------+      +-----+-----+  +----+---+  +--------+--------+   +--------+---------+
         |                      |             |               |                     |
         |                      |             |  [BLOQUEIO]   | (Portas DICOM/HL7)  |
         X----------------------+-------------+------\ /------+                     |
         | (Comunicação lateral totalmente barrada)   X                             |
         |                                           / \                            |
         |                                  +-------v---v------+                    |
         +--------------------------------->|  VLAN 90 (DC)    |<-------------------X
                                            | PACS, HIS e PEP  | (Isolamento Absoluto:
                                            +------------------+  Somente Saída Web)

**Figura 4.2:** Matriz de isolamento de tráfego, microssegmentação médica (IoMT) e encaminhamento perimetral.

#### 4.3 Plano de Endereçamento IP Estruturado (VLSM)

Adotou-se o prefixo privado RFC 1918 10.0.0.0/8, subdividido em blocos /16 por unidade geográfica, garantindo sumarização imediata de rotas e ampla escalabilidade para novas filiais. As funções foram padronizadas pelo terceiro octeto em todas as unidades:

| Localidade | VLAN | Finalidade Funcional | Sub-rede IPv4 | Máscara | Gateway | Hosts Úteis |
|---|---|---|---|---|---|---|
| **São Paulo**<br>**(Hospital Central)**<br>**10.10.0.0/16** | 10 | Administração Geral | 10.10.10.0/24 | 255.255.255.0 | 10.10.10.1 | 254 |
| **São Paulo**<br>**(Hospital Central)**<br>**10.10.0.0/16** | 20 | Área Assistencial / Postos | 10.10.20.0/24 | 255.255.255.0 | 10.10.20.1 | 254 |
| **São Paulo**<br>**(Hospital Central)**<br>**10.10.0.0/16** | **30** | **Equipamentos Médicos (IoMT)** | 10.10.30.0/24 | 255.255.255.0 | 10.10.30.1 | 254 |
| **São Paulo**<br>**(Hospital Central)**<br>**10.10.0.0/16** | 40 | Telefonia VoIP e Telefones IP | 10.10.40.0/24 | 255.255.255.0 | 10.10.40.1 | 254 |
| **São Paulo**<br>**(Hospital Central)**<br>**10.10.0.0/16** | 50 | CFTV / Câmeras de Vigilância | 10.10.50.0/24 | 255.255.255.0 | 10.10.50.1 | 254 |
| **São Paulo**<br>**(Hospital Central)**<br>**10.10.0.0/16** | 60 | Wi-Fi Corporativo (Colaboradores) | 10.10.60.0/24 | 255.255.255.0 | 10.10.60.1 | 254 |
| **São Paulo**<br>**(Hospital Central)**<br>**10.10.0.0/16** | 70 | Wi-Fi Visitantes (Público) | 10.10.70.0/24 | 255.255.255.0 | 10.10.70.1 | 254 |
| **São Paulo**<br>**(Hospital Central)**<br>**10.10.0.0/16** | 80 | Gerência In-Band / Ativos | 10.10.80.0/24 | 255.255.255.0 | 10.10.80.1 | 254 |
| **São Paulo**<br>**(Hospital Central)**<br>**10.10.0.0/16** | **90** | **Data Center / Servidores Centrais** | 10.10.90.0/24 | 255.255.255.0 | 10.10.90.1 | 254 |
| **Campinas** | 10 a 80 | VLANs Regionais (Réplicas Funcionais) | 10.20.X.0/24 | 255.255.255.0 | 10.20.X.1 | 254 por VLAN |
| **Sorocaba** | 10 a 80 | VLANs Regionais (Réplicas Funcionais) | 10.30.X.0/24 | 255.255.255.0 | 10.30.X.1 | 254 por VLAN |
| **Jundiaí** | 10 a 80 | VLANs Regionais (Réplicas Funcionais) | 10.40.X.0/24 | 255.255.255.0 | 10.40.X.1 | 254 por VLAN |

#### 4.4 Mecanismos de QoS, Voz sobre IP (VoIP) e WLAN

- **Marcação de Pacotes DiffServ:** Pacotes de voz em tempo real (RTP) recebem classe DSCP 46 (Expedited Forwarding - EF), alocados na fila de baixa latência (LLQ) de todos os comutadores. Sinalização SIP na VLAN 40 opera com DSCP 24 (CS3). Tráfego hospitalar de missão crítica opera com DSCP 26 (AF31), enquanto visitantes recebem tratamento *Best Effort* (DSCP 0).
- **Arquitetura de Telefonia IP:** A central PABX IP opera de forma virtualizada e redundante no Data Center de São Paulo, conectada a dois troncos SIP externos. Aparelhos IP dispõem de porta switch integrada no padrão PoE (802.3af), permitindo compartilhar o ponto de rede da tomada de trabalho com a estação de trabalho do usuário.
- **WLAN Gerenciada:** Controladora wireless centralizada em HA supervisiona os APs distribuídos. Emissão de 3 SSIDs lógicos:
  - HOSP-CORP: Para colaboradores; autenticação 802.1X/EAP-TLS integrada ao Active Directory.
  - HOSP-MED: Para aparelhos médicos móveis; WPA3-Personal com chaves dinâmicas e lista branca MAC (MAB).
  - HOSP-GUEST: Para visitantes e pacientes; portal cautivo com termo LGPD, isolamento total entre clientes (*Client Isolation*) e saída direta para a Internet sem alcance às redes corporativas.

### 5. PROJETO FÍSICO DA REDE (FASE 3)

O projeto físico converte as diretrizes de comutação em ativos alocados nas salas técnicas e shafts prediais existentes, garantindo o cabeamento estruturado e o atendimento da margem de expansão contratual mínima de 10% sobre o total de pontos.

#### 5.1 Topologia Física Predial e Distribuição de Salas Técnicas / Shafts

A Figura 5.1 apresenta a distribuição dos armários de telecomunicações e shafts nas quatro localidades. No Hospital Central de São Paulo, o backbone vertical é composto por cabos ópticos multimodo OM4 de 10 Gbps conectorizados em DIOs de 24 fibras, descendo do Data Center (2º Andar) em direção aos shafts dos pavimentos inferiores através de eletrocalhas secas dedicadas.

+==============================================================================+
  | HOSPITAL CENTRAL (SÃO PAULO) - PRÉDIO DE 3 ANDARES (180 PONTOS NOMINAIS)     |
  +==============================================================================+
  | [ 2º ANDAR ] SALA TÉCNICA PRINCIPAL (DATA CENTER)                            |
  |  - Racks 42U Fechados: Core L3 Stack, NGFW HA, Servidores e Storage NVR      |
  |  - Atende: TI, Data Center, Diretoria e Sala de Monitoramento (50 Pontos)    |
  +--------------------------------------+---------------------------------------+
                                         | Backbone Óptico OM4 10GbE Redundante
                                         | (Descida via Shaft Vertical Protegido)
  +--------------------------------------v---------------------------------------+
  | [ 1º ANDAR ] SALA TÉCNICA / SHAFT 01                                         |
  |  - Rack 24U: 2x Switches 48 Portas PoE+ em Stack Virtual                     |
  |  - Atende: Consultórios, Enfermagem, Laboratórios, Imagem (70 Pontos)        |
  +--------------------------------------+---------------------------------------+
                                         | Backbone Óptico OM4 10GbE Redundante
                                         | (Descida via Shaft Vertical Protegido)
  +--------------------------------------v---------------------------------------+
  | [ TÉRREO ] SALA TÉCNICA / SHAFT 02                                           |
  |  - Rack 24U: 2x Switches 48 Portas PoE+ em Stack Virtual                     |
  |  - Atende: Recepção, Pronto Atendimento, Farmácia, Administração (60 Pontos) |
  +==============================================================================+

  +==============================================================================+
  | UNIDADE REGIONAL CAMPINAS - PRÉDIO DE 2 ANDARES (90 PONTOS NOMINAIS)         |
  +==============================================================================+
  | [ 1º ANDAR ] Rack 24U: Consultórios, Enfermagem e Administração (45 Pontos)  |
  |      ^ Backbone Óptico 10GbE                                                 |
  | [ TÉRREO ] Rack 24U / Sala Técnica: Recepção, Coleta, Lab e Imagem (45 Pontos)|
  +==============================================================================+

  +==============================================================================+
  | UNIDADES REGIONAIS TÉRREO ÚNICO (SOROCABA E JUNDIAÍ)                         |
  +==============================================================================+
  | - Sorocaba: Sala Técnica Única - Rack 24U - Atende 70 Pontos Nominais        |
  | - Jundiaí: Sala Técnica Única - Rack 24U - Atende 50 Pontos Nominais         |
  +==============================================================================+

**Figura 5.1:** Topologia física predial, interligação vertical por shafts e distribuição de salas técnicas.

#### 5.2 Elevação de Racks: Data Center Central (42U) e Filiais Regionais (24U)

A Figura 5.2 detalha a ocupação física em Unidades de Rack (U) do armário central do Data Center em São Paulo (42U) e do armário padrão das salas técnicas das unidades regionais (24U), evidenciando a correta distribuição de espaço térmico e expansão futura:

[ RACK PRINCIPAL DATA CENTER (SP - 42U) ]             [ RACK REGIONAL FILIAIS (24U) ]
+----------------------------------------------------+   +------------------------------------+
| 42U: KVM / Monitor Retrátil de Gestão Local (1U)   |   | 24U: DIO Óptico 12 Fibras (1U)     |
| 41U: Guia de Cabos Horizontal                      |   | 23U: Patch Panel Cat6A 24P (1U)    |
| 40U: DIO Óptico 24F (Backbone Vertical OM4)        |   | 22U: Patch Panel Cat6A 24P (1U)    |
| 39U: Patch Panel Cat6A 24 Portas                   |   | 21U: Patch Panel Cat6A 24P (VoIP)  |
| 38U: Patch Panel Cat6A 24 Portas                   |   | 20U: Patch Panel Cat6A 24P (Exp.)  |
| 37U: Guia de Cabos Horizontal                      |   | 19U: Guia de Cabos Horizontal      |
| 36U: Switch Core L3 Primário 24x 10GbE SFP+ (1U)   |   | 18U: Switch Acesso 48P PoE+ (1U)   |
| 35U: Switch Core L3 Secundário 24x 10GbE SFP+ (1U) |   | 17U: Switch Acesso 48P PoE+ (1U)   |
| 34U: Guia de Cabos Horizontal                      |   | 16U: Guia de Cabos Horizontal      |
| 33U: Firewall NGFW Cluster Nó A (1U)               |   | 15U: SD-WAN Edge / Router (1U)     |
| 32U: Firewall NGFW Cluster Nó B (1U)               |   | 14U: Modem Óptico ISP 1 (1U)       |
| 31U: Guia de Cabos Horizontal                      |   | 13U: Modem Óptico ISP 2 Backup (1U)|
| 30U: Controladora Wi-Fi Primária WLC (1U)          |   | 12U: Guia de Cabos Horizontal      |
| 29U: Controladora Wi-Fi Backup WLC (1U)            |   | 11U: Storage NVR Compacto 16ch (2U)|
| 28U-26U: Espaço Reservado para Expansão Futura     |   | 10U: [Continuação NVR Local]       |
| 25U-24U: Servidor 01 (HIS / PEP Prontuário - 2U)   |   | 09U-06U: Painel Cego / Reserva     |
| 23U-22U: Servidor 02 (PACS / Diagnóstico Imagem)   |   | 05U: Bandeja Metálica de Apoio     |
| 21U-20U: Servidor 03 (PABX IP Asterisk VoIP - 2U)  |   | 04U-03U: No-Break Rack 3kVA (2U)   |
| 19U-18U: Servidor 04 (AD / DNS / NMS / SIEM - 2U)  |   | 02U-01U: Régua PDU Gerenciável     |
| 17U-14U: Storage NAS/SAN Gravação CFTV (4U)        |   +------------------------------------+
| 13U-08U: Espaço Livre para Chassi Adicional        |
| 07U-04U: Banco de No-Breaks Dupla Conversão (4U)   |
| 03U-01U: Réguas PDU Monitoradas A e B Verticais    |
+----------------------------------------------------+

**Figura 5.2:** Diagramas de elevação física de racks para o Data Center de SP (42U) e filiais (24U).

#### 5.3 Dimensionamento de Portas e Equipamentos (+10% Expansão Garantida)

Todos os switches de acesso adotados contam com 48 portas 10/100/1000Base-T PoE+ (802.3at) e 4 uplinks 10GbE SFP+. O dimensionamento atende com folga superior a exigência de 10% de expansão:

| Unidade / Prédio | Pontos Nominais | Exigência (+10%) | Switches 48P PoE+ | Portas Ativas | APs Wi-Fi 6 | Câmeras IP | Telefones IP |
|---|---|---|---|---|---|---|---|
| **São Paulo (Térreo)** | 60 | 66 | 2x Switches (Stack) | 96 | 8 | 12 | 25 |
| **São Paulo (1º Andar)** | 70 | 77 | 2x Switches (Stack) | 96 | 10 | 12 | 25 |
| **São Paulo (2º Andar / DC)** | 50 | 55 | 2x Switches (Stack) | 96 | 6 | 8 | 20 |
| **Campinas (Térreo + 1º)** | 90 | 99 | 3x Switches (Distr.) | 144 | 10 | 16 | 35 |
| **Sorocaba (Térreo)** | 70 | 77 | 2x Switches (Stack) | 96 | 8 | 12 | 25 |
| **Jundiaí (Térreo)** | 50 | 55 | 2x Switches (Stack) | 96 | 6 | 10 | 18 |
| **TOTAIS GERAIS** | **390** | **429** | **13 Switches (+ 2 Cores)** | **624 Portas** | **48 APs** | **70 Câmeras** | **148 Telefones** |

### 6. PLANO DE IMPLANTAÇÃO E CRONOGRAMA (FASE 4)

A execução do projeto abrange 12 semanas (aproximadamente 3 meses), estruturada para viabilizar a validação progressiva e garantir impacto zero na assistência aos pacientes:

| Fase | Etapa do Projeto | Período | Principais Entregáveis e Marcos |
|---|---|---|---|
| **01** | Levantamento Físico e Vistoria | Semana 1 | Validação de tubulações secas, inspeção de shafts e mapa de pontos atualizado. |
| **02** | Projeto Executivo Detalhado | Semana 2 | Endereçamento VLSM definitivo, matriz de ACLs, perfis de QoS e compras de ativos. |
| **03** | Montagem Núcleo Data Center (SP) | Semanas 3 a 4 | Ativação do Core L3 Stack, Cluster NGFW HA, Servidores Centrais e WLC. |
| **04** | Ativação WAN e Túneis SD-WAN | Semana 4 | Homologação de links redundantes, túneis IPsec e validação de failover automático. |
| **05** | Implantação Regional Campinas | Semanas 5 a 6 | Ativação de switches nos 2 andares, APs, CFTV, telefonia IP e testes de acesso ao PEP. |
| **06** | Implantação Regional Sorocaba | Semana 7 | Comissionamento da sala técnica central, VoIP local e isolamento de rede visitante. |
| **07** | Implantação Regional Jundiaí | Semana 8 | Instalação de switches, câmeras, ramais VoIP e integração completa à SD-WAN. |
| **08** | Migração de Acesso Hospital Central | Semanas 9 a 10 | Corte de estações nos 3 pavimentos de SP, ativação 802.1X e bloqueio rígido IoMT. |
| **09** | Auditoria de Segurança e Aceite | Semana 11 | Pentest interno, teste de estresse de voz, simulação de queda de link e aprovação formal. |
| **10** | Operação Assistida e Treinamento | Semana 12 | Acompanhamento 24/7 com equipe de suporte, entrega do As-Built e encerramento. |

### 7. ORÇAMENTO DETALHADO (TCO - ATIVOS E CONECTIVIDADE)

Em rigorosa consonância com o edital da disciplina, foram expressamente excluídos custos de cabeamento passivo, conectores, canaletas, racks, no-breaks e sistemas de climatização. O orçamento contempla estritamente os ativos de rede, appliances de segurança, servidores, telefonia, plataformas de software e os serviços mensais de links de Internet empresarial:

#### 7.1 CAPEX (Aquisição de Ativos e Licenciamento Permanente)

| Equipamento / Ativo de Rede | Qtd. | Valor Unitário (R$) | Valor Total (R$) |
|---|---|---|---|
| Next-Generation Firewall (Cluster NGFW HA em SP) | 2 | R$ 22.000,00 | R$ 44.000,00 |
| Switch Core Layer 3 (Stack 24x 10GbE SFP+ Data Center) | 2 | R$ 24.000,00 | R$ 48.000,00 |
| Switch Acesso 48 Portas Gigabit PoE+ (Gerenciável L2/L3) | 13 | R$ 7.500,00 | R$ 97.500,00 |
| Roteador / Appliance SD-WAN Edge para Filiais e Borda | 8 | R$ 4.500,00 | R$ 36.000,00 |
| Controladora Wireless (WLC em Alta Disponibilidade) | 2 | R$ 9.000,00 | R$ 18.000,00 |
| Access Point Wi-Fi 6 Corporativo Dual-Band PoE+ | 48 | R$ 1.500,00 | R$ 72.000,00 |
| Câmera IP Full HD Dome/Bullet PoE com Codec H.265 | 70 | R$ 650,00 | R$ 45.500,00 |
| Telefone IP Corporativo com Display e Switch 2 Portas GbE | 148 | R$ 650,00 | R$ 96.200,00 |
| Servidor Corporativo Rack 2U (Duplo Processador, 128GB RAM) | 6 | R$ 12.000,00 | R$ 72.000,00 |
| Storage NAS/SAN para Gravação CFTV e Backups | 2 | R$ 18.000,00 | R$ 36.000,00 |
| Plataforma de Monitoramento de Infraestrutura (NMS / Zabbix Enterprise) | 1 | R$ 12.000,00 | R$ 12.000,00 |
| Plataforma SIEM / Gerenciamento de Logs de Segurança | 1 | R$ 20.000,00 | R$ 20.000,00 |
| Serviços de Implantação, Configuração Avançada e Turnkey | 1 | R$ 60.000,00 | R$ 60.000,00 |
| **SUBTOTAL CAPEX** | **--** | **--** | **R$ 657.200,00** |

#### 7.2 OPEX (Custos Recorrentes de Conectividade - Anual)

| Serviço de Telecomunicações | Qtd. Links | Custo Mensal (R$) | Custo Anual (R$) |
|---|---|---|---|
| Taxa de Instalação e Ativação de Circuitos Empresariais | 8 | R$ 2.500,00 (única) | R$ 20.000,00 |
| Links de Internet Fibra Corporativa com SLA (2 por unidade) | 8 | R$ 9.600,00/mês | R$ 115.200,00 |
| **SUBTOTAL OPEX (ANO 1)** | **8 Links** | **--** | **R$ 135.200,00** |

**INVESTIMENTO TOTAL ESTIMADO (TCO ANO 1 - CAPEX + OPEX): R$ 792.400,00**

### 8. DECLARAÇÃO DE USO DE INTELIGÊNCIA ARTIFICIAL

Conforme as normas da disciplina, o grupo declara o uso de ferramentas de inteligência artificial generativa (Google Gemini e ChatGPT) como apoio na formatação e padronização das tabelas técnicas, nos esquemas lógicos e físicos em texto e na verificação de consistência dos cálculos de sub-redes VLSM. As decisões de projeto, como o isolamento dos equipamentos médicos (IoMT) e o dimensionamento dos switches PoE, foram dos integrantes, que também corrigiram sugestões da IA fora do escopo do edital, como a inclusão de cabeamento passivo e geradores no orçamento.

### 9. REFERÊNCIAS NORMATIVAS E BIBLIOGRÁFICAS

- ASSOCIAÇÃO BRASILEIRA DE NORMAS TÉCNICAS. **ABNT NBR 14565: Cabeamento estruturado para edifícios comerciais e data centers**. Rio de Janeiro: ABNT, 2019.
- FATEC Americana. **Metodologia de Projeto de Redes de Computadores: Descrição do Projeto - Rede Hospitalar** (edital da disciplina). 2026.
- IEEE STANDARDS ASSOCIATION. **IEEE Std 802.1Q: Bridges and Bridged Networks (VLAN Tagging)**. New York: IEEE, 2018.
- IEEE STANDARDS ASSOCIATION. **IEEE Std 802.11ax: High Efficiency WLAN (Wi-Fi 6)**. New York: IEEE, 2021.
- INTERNET ENGINEERING TASK FORCE (IETF). **RFC 1918: Address Allocation for Private Internets**. 1996.
- INTERNET ENGINEERING TASK FORCE (IETF). **RFC 2328: OSPF Version 2**. 1998.
- INTERNET ENGINEERING TASK FORCE (IETF). **RFC 4301: Security Architecture for the Internet Protocol (IPsec)**. 2005.
- OPPENHEIMER, Priscilla. **Top-Down Network Design: A systems analysis approach to enterprise network design**. 3. ed. Indianapolis: Cisco Press, 2011.
