# Falhas de concorrência em processos e threads, com CVEs reais

> Estudo conceitual individual de Sistemas Operacionais da FATEC
> Americana (2025) sobre falhas comuns em computação concorrente:
> race condition, falta de sincronização, agendamento inadequado, mau
> uso de threads, livelock e starvation. Cada falha é ligada a CVEs
> reais registradas em softwares conhecidos, com a forma de prevenção.
>
> Leitura para SOC: falha de concorrência vira incidente quando o
> sintoma aparece em produção como travamento, corrupção de dados,
> vazamento entre sessões ou escalada de privilégio, muitas vezes sem
> um exploit clássico por trás. Conhecer essas classes ajuda a triar
> alertas de instabilidade e a ler um boletim de CVE entendendo a
> causa raiz, não só o produto afetado.

---

## Introdução

Neste trabalho, a ideia é explorar algumas falhas bem comuns que podem
rolar em sistemas onde vários processos ou threads rodam ao mesmo
tempo, o que a gente chama de computação concorrente. Entre os
problemas mais conhecidos, temos: race condition, falta de
sincronização, agendamento meio torto (improper scheduling), mau uso de
threads, livelock e starvation.

Para cada um desses casos, trouxemos exemplos reais de vulnerabilidades
encontradas em softwares, todas registradas com identificadores CVE. O
foco aqui não é só apontar o erro, mas entender o que causou, como se
repete e o que pode ser feito pra evitar. É um jeito de aprender na
prática como escrever código mais seguro.

## O que é CVE, afinal?

CVE quer dizer Common Vulnerabilities and Exposures (ou
"Vulnerabilidades e Exposições Comuns"). É um tipo de "RG" pra falhas
de segurança: cada uma ganha um código único, no formato
CVE-AAAA-NNNNN, e isso facilita a comunicação entre devs, analistas de
segurança e empresas. Todo mundo sabe que está falando da mesma falha.

Esses registros são públicos e ficam disponíveis em bancos como o
CVE.org e o NVD da NIST, o que ajuda a comunidade a se manter
atualizada e mais protegida.

## Tipos de falhas e exemplos de CVEs

Trabalhar com sistemas que usam múltiplos processos ou threads exige
cuidado. Quando duas tarefas acessam o mesmo recurso ao mesmo tempo, o
resultado pode ser caótico e, muitas vezes, perigoso.

### Race condition (condição de corrida)

Aqui é quando duas ou mais threads acessam ou modificam dados ao mesmo
tempo, e o comportamento final depende de quem "chega primeiro". Isso
pode causar corrupção de dados, vazamento de informações e até
travamentos.

Exemplos de CVEs:

- **CVE-2025-47545**, plugin Ays Pro Poll Maker (WordPress): falha ao
  lidar com acessos simultâneos.
- **CVE-2024-2913**, projeto mintplex-labs/anything-llm: várias contas
  podiam ser criadas com o mesmo link, por conta de requisições
  concorrentes.
- **CVE-2024-7348**, pg_dump do PostgreSQL: falha TOCTOU permite que
  arquivos sejam trocados entre verificação e uso, podendo gerar
  escalada de privilégios.

**Como evitar:** usar locks, mutexes, semáforos ou operações atômicas
sempre que houver dados compartilhados.

### Falta de sincronização

Esse tipo de falha acontece quando os acessos concorrentes não são
devidamente controlados. Sem um mecanismo de sincronização, qualquer
thread pode acessar e modificar dados a qualquer momento, e isso é um
convite ao erro.

Exemplos de CVEs:

- **CVE-2024-24254**, PX4 Autopilot: falta de sincronização ao carregar
  geofences.
- **CVE-2017-0343**, NVIDIA Windows GPU Driver: falha permite
  travamentos e escalada de privilégios.
- **CVE-2024-30387**, Junos OS: interfaces de rede podem travar e
  reiniciar por falta de controle entre processos.

**Como evitar:** proteger seções críticas com mecanismos de
sincronização adequados e garantir que acessos paralelos não interfiram
uns nos outros.

### Agendamento inadequado (improper scheduling)

Aqui o problema é a forma como o sistema escolhe qual processo vai
rodar, e em que momento. Se isso for feito de forma errada, pode
permitir que tarefas maliciosas ganhem privilégios ou causem falhas de
segurança.

Exemplos de CVEs:

- **CVE-2014-4074**, Windows Task Scheduler: usuários locais podiam
  ganhar permissões maiores do que deveriam.
- **CVE-2010-3338**, Windows: execução de tarefas com privilégios
  indevidos.

**Como evitar:** usar políticas de agendamento justas, seguir o
princípio do menor privilégio e sempre validar os dados das tarefas
programadas.

### Mau uso de threads (misuse of threads)

Usar threads do jeito errado é pedir pra ter dor de cabeça. Pode ser
desde criar threads demais até não proteger direito os dados que elas
acessam. Resultado: travamentos, comportamentos estranhos e falhas de
segurança.

Exemplos de CVEs:

- **CVE-2021-43980**, Apache Tomcat: conexões compartilhavam o mesmo
  Http11Processor, causando vazamento de dados.
- **CVE-2024-3979**, COVESA vsomeip: condição de corrida local devido
  ao uso impróprio de threads.
- **CVE-2017-20004**, Rust: falha no MutexGuard permite acesso inseguro
  à memória.

**Como evitar:** seguir as boas práticas da linguagem que estiver
usando e sempre cuidar bem da sincronização entre threads.

### Livelock

No livelock, os processos ficam ocupados, mas não conseguem sair do
lugar. É como duas pessoas tentando abrir passagem uma pra outra e se
movendo ao mesmo tempo: ficam eternamente se esquivando, mas ninguém
passa.

Exemplos de CVEs:

- **CVE-2011-3131**, Xen: DMA malicioso gerava livelock no host.
- **CVE-2024-26759**, kernel Linux: falhas de paginação geravam
  repetição de tarefas sem fim.
- **CVE-2022-3252**, SwiftNIO Extras: entrada maliciosa forçava o
  sistema a descomprimir dados eternamente.

**Como evitar:** usar timeouts, limites de repetição e mecanismos de
backoff para sair de loops improdutivos.

### Starvation (inanição)

Neste caso, uma thread ou processo simplesmente nunca consegue rodar
porque outras sempre têm prioridade. Isso pode levar à lentidão ou ao
travamento completo do sistema.

Exemplo de CVE:

- **CVE-2025-29916**, Suricata: regras mal configuradas causavam uso
  excessivo de memória e impediam outras tarefas de executarem.

**Como evitar:** definir prioridades de forma justa e garantir que
todos os processos tenham uma chance de usar os recursos do sistema.
