# Superfície de ataque físico em meios guiados

> Relatório da disciplina de Infraestrutura Física em Redes de
> Computadores, FATEC Americana, produzido em dupla com Júlia Hijano.
> Análise comparativa de par trançado, cabo coaxial e fibra óptica sob a
> ótica da segurança física.
>
> Leitura para SOC: nem todo incidente começa num log. Interceptação
> física de cabeamento não gera alerta em SIEM, e é exatamente por isso
> que a escolha do meio de transmissão e os controles de camada 1 fazem
> parte da defesa em profundidade. Quem monitora rede precisa saber
> onde a visibilidade termina.

---

## Introdução

A segurança de uma rede não se resume às camadas lógicas, como
firewalls, criptografia e autenticação. A camada física, formada por
cabos, conectores e meio de transmissão, representa uma superfície de
ataque concreta e frequentemente subestimada.

Este relatório compara três meios guiados amplamente utilizados, par
trançado (UTP/STP), cabo coaxial e fibra óptica, para compreender como
cada um influencia a exposição a ataques físicos, como interceptação de
sinal, vazamento eletromagnético e facilidade de exploração. A análise é
especialmente relevante para ambientes críticos, como data centers,
instalações governamentais, redes bancárias e infraestruturas
industriais.

## Os três meios

### Par trançado (UTP e STP)

É o meio mais utilizado em redes locais. Pares de fios de cobre torcidos
entre si reduzem a interferência eletromagnética mútua, o crosstalk. Na
variação UTP não há blindagem metálica adicional, é o cabo comum e
barato de escritórios e residências. Na variação STP há blindagem
individual ou coletiva dos pares, com maior proteção contra
interferências externas.

Do ponto de vista da segurança física, é o mais vulnerável dos três. O
sinal elétrico gera um campo eletromagnético ao redor do cabo, que pode
ser captado sem contato direto com o fio, técnica conhecida como passive
EMI eavesdropping. A interceptação por derivação, o tapping, também é
relativamente simples: com acesso físico ao cabeamento, um atacante pode
instalar um grampo indutivo ou derivar diretamente o par, copiando os
dados sem interromper o serviço, o que torna o ataque difícil de
detectar.

### Cabo coaxial

Composto por condutor central de cobre, camada de dielétrico, malha
metálica de blindagem e capa plástica externa. Foi muito usado em redes
Ethernet antigas (10BASE2 e 10BASE5) e ainda aparece em TV a cabo, CCTV
e aplicações industriais.

A malha metálica oferece proteção moderada contra vazamento
eletromagnético, dificultando a interceptação passiva por emissões. A
interceptação ativa continua possível, mas exige ferramentas mais
especializadas, como splitters de RF e equipamentos de monitoramento de
sinal. Em topologias legadas de barramento, um comprometimento em
qualquer ponto do cabo podia afetar toda a rede.

### Fibra óptica

Transmite dados por pulsos de luz em núcleo de vidro ou plástico de alta
pureza. Por não usar sinais elétricos, elimina o vazamento
eletromagnético, tornando a interceptação passiva por emissão de campo
praticamente impossível.

A interceptação ativa, o optical tapping, é tecnicamente possível, mas
complexa e cara: exige equipamentos especializados, como optical
splitters e power meters, e qualquer dobramento do cabo para desviar a
luz causa atenuação mensurável do sinal, detectável por monitoramento
OTDR (Optical Time Domain Reflectometry). Por isso é o meio recomendado
para ambientes de alta segurança, como data centers de missão crítica e
redes militares, governamentais e bancárias.

## Tabela comparativa

| Critério | Par trançado (UTP/STP) | Coaxial | Fibra óptica |
|---|---|---|---|
| Interceptação de sinais (tapping) | Alto | Médio | Baixo |
| Vazamento eletromagnético (EMI) | Alto | Médio | Baixo |
| Dificuldade de exploração | Baixo | Médio | Alto |
| Detecção de intrusão física | Difícil | Moderada | Fácil, detectável |
| Custo de ataque | Baixo, equipamentos comuns | Moderado, ferramentas especializadas | Alto, equipamento caro e habilidade |
| Blindagem nativa | Fraca (UTP) a moderada (STP) | Moderada, malha metálica | Excelente, imune a EMI |
| Risco sem contato físico direto | Alto | Médio | Baixo |
| Aplicações típicas | LANs corporativas e escritórios | TV a cabo e redes legadas | Data centers, backbones e ambientes críticos |

## Implicações para o projeto de redes seguras

Onde a confidencialidade é crítica, como instituições financeiras,
hospitais e órgãos governamentais, a recomendação é fibra óptica no
backbone e nos segmentos mais sensíveis. Para redes corporativas
convencionais, par trançado Cat6A ou superior, com STP em ambientes de
alta interferência, oferece equilíbrio razoável entre custo e segurança,
desde que acompanhado de medidas complementares:

- Controle de acesso físico rigoroso a salas de cabeamento, patch panels
  e dutos.
- Monitoramento do estado de cabos e portas de switch para identificar
  conexões não autorizadas.
- Lacres e selos de segurança em conectores e portas não utilizadas.
- Detecção de intrusão físico-lógica com 802.1X e NAC (Network Access
  Control).
- Inspeção periódica do cabeamento, especialmente em áreas de acesso
  público ou compartilhado.

O coaxial não é recomendado para novas instalações de rede de dados,
ficando restrito a aplicações legadas ou de vídeo e RF já instaladas.

## Conclusão

Os três meios apresentam perfis de risco físico bem distintos. O UTP,
apesar da ampla adoção e do baixo custo, é o mais vulnerável à
interceptação e ao vazamento eletromagnético. O coaxial ocupa posição
intermediária. A fibra óptica oferece o maior nível de segurança física
e é o meio de escolha para ambientes críticos.

A segurança da camada 1 é a primeira linha de defesa, e deve ser
combinada com criptografia de ponta a ponta, autenticação forte e
segmentação lógica, numa postura de defesa em profundidade.

## Referências

- TANENBAUM, Andrew S.; WETHERALL, David. Redes de Computadores. 5. ed.
  São Paulo: Pearson, 2011.
- FOROUZAN, Behrouz A. Comunicação de Dados e Redes de Computadores.
  4. ed. Porto Alegre: AMGH, 2010.
- KUROSE, James F.; ROSS, Keith W. Redes de Computadores e a Internet.
  7. ed. São Paulo: Pearson, 2013.
- National Security Agency (NSA). TEMPEST: A Signal Problem. NSA
  Technical Reports, 2017.
- ANATEL / ABNT NBR 14565. Procedimento básico para elaboração de
  projetos de cabeamento de telecomunicações para edifícios comerciais.
- IEEE 802.1X. Port-Based Network Access Control. IEEE Standards
  Association, 2020.
