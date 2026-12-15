# Vulnerabilidades de escalonamento de privilégio no Windows

> Estudo acadêmico individual de Sistemas Operacionais da FATEC Americana
> (2025): revisão de três CVEs públicas de escalonamento local de
> privilégio no Windows, com descrição, impacto, exploração e prevenção
> de cada uma, a partir de fontes primárias e de análises públicas.
> É um estudo bibliográfico, sem laboratório nem exploração executada.
>
> Leitura para SOC: escalonamento local é a etapa que transforma um
> acesso inicial comum, por exemplo um usuário que abriu um anexo
> malicioso, em controle total do host. Para detecção, os sinais estão
> no comportamento: processo comum carregando driver, IOCTL anômalo
> para drivers do kernel e alterações em chaves de registro sensíveis
> como Image File Execution Options. Para priorização de patch, CVEs
> exploradas ativamente e listadas no catálogo KEV da CISA vêm primeiro,
> mesmo quando o CVSS não é o mais alto da fila.

---

## CVE-2024-35250: driver do Kernel Streaming (ks.sys)

### Descrição

O driver de Kernel Streaming (ks.sys) do Windows possui uma falha de
verificação de ponteiros não confiáveis. Essa vulnerabilidade permite
que um processo local envie comandos IOCTL especiais ao driver e realize
operações arbitrárias, como escrita em memória do kernel e substituição
do token de processos. Em outras palavras, o Windows não valida
corretamente o acesso a estruturas internas do ks.sys, abrindo brecha
para ação maliciosa.

### Impacto

Um invasor local com privilégios de usuário pode explorar essa falha
para elevar-se a NT AUTHORITY/SYSTEM. Isso significa que ele ganha
privilégios totais sobre o sistema, podendo instalar programas, acessar
ou excluir dados sensíveis e comprometer a integridade do sistema
operacional. De fato, essa vulnerabilidade tem alto impacto (CVSS 7.8)
e pode levar ao comprometimento total da máquina, dado o acesso de
nível kernel que oferece ao atacante.

### Exploração

Para explorar a falha, o invasor envia um IOCTL malicioso ao driver
ks.sys. Esse comando especialmente elaborado faz com que o código
vulnerável do driver trate incorretamente um ponteiro de usuário,
permitindo sobrescrever qualquer endereço de memória do kernel. Em
seguida, o invasor pode, por exemplo, substituir o token de um processo
privilegiado pelo seu próprio, ganhando acesso a privilégios elevados.
Em síntese, qualquer processo local sem privilégios elevados pode usar
essa técnica para executar código com permissão de sistema.

### Prevenção

- **Aplicar atualizações:** instalar imediatamente o patch de segurança
  do Windows liberado em junho de 2024, que corrige a vulnerabilidade
  no ks.sys.
- **Controlar drivers:** restringir a instalação de drivers de origem
  desconhecida ou não assinados, evitando ataques do tipo "Bring Your
  Own Vulnerable Driver".
- **Políticas de privilégio:** manter os sistemas com políticas de
  privilégio mínimo, evitando que usuários comuns possam carregar
  componentes do kernel sem autorização.

## CVE-2023-21768: driver auxiliar WinSock (afd.sys)

### Descrição

A falha CVE-2023-21768 afeta o driver AFD.sys (Ancillary Function Driver
para o WinSock) do Windows. Nesse caso, o driver não valida corretamente
requisições de I/O vindas do modo usuário. Especificamente, ele permite
que um atacante envie uma requisição IOCTL maliciosa que causa um buffer
overflow, levando à execução de código arbitrário no contexto do kernel.
Em outras palavras, um simples pedido de I/O malformado pode ser usado
para contornar a segurança do driver de rede.

### Impacto

Quando explorada com sucesso, essa vulnerabilidade dá ao invasor a
capacidade de executar código no modo kernel com privilégios elevados.
Isso permite que ele instale programas, altere ou exclua arquivos, crie
contas de usuário administrativas e realize outras ações maliciosas com
controle total sobre o sistema afetado. O ataque requer apenas acesso
local (por exemplo, uma conta de usuário normal) e, uma vez dentro, o
atacante pode expandir privilégios e movimentar-se lateralmente na rede.

### Exploração

O processo de exploração consiste em enviar ao driver AFD uma requisição
IOCTL especialmente criada. Ao processar essa requisição, o driver sofre
um estouro de buffer que sobrescreve áreas críticas da memória do
kernel. Em seguida, o código injetado pelo invasor é executado com
privilégios elevados. Em testes de prova de conceito, o exploit procura
o token de segurança de um processo privilegiado (por exemplo, cmd.exe
de administrador) e o aplica a um processo controlado pelo atacante,
elevando assim suas permissões. Esse método não requer interação
adicional do usuário, bastando que o atacante já tenha acesso local ao
sistema vulnerável.

### Prevenção

- **Atualizar o sistema:** aplicar imediatamente as atualizações de
  segurança do Windows assim que forem disponibilizadas pela Microsoft
  (o patch foi incluído nos boletins seguintes).
- **Mitigações temporárias:** até a correção oficial, recomenda-se
  desabilitar temporariamente o driver AFD se possível (o que afetará
  as funcionalidades de rede baseadas em Winsock).
- **Restrições de rede e usuários:** limitar o acesso de usuários comuns
  às funções de rede e aplicar o princípio do menor privilégio. É
  importante restringir o uso de contas com privilégios elevados e
  monitorar atividades incomuns no serviço de rede (Winsock).

## CVE-2024-26169: serviço de relato de erro do Windows (WER)

### Descrição

A vulnerabilidade CVE-2024-26169 reside no serviço Windows Error
Reporting (WER), especificamente no módulo werkernel.sys. Esse serviço
utiliza um descritor de segurança nulo ao criar novas chaves de
registro, ou seja, não define restrições de acesso aos objetos criados.
O exploit aproveita isso para criar uma subchave em
`HKLM\Software\Microsoft\Windows NT\CurrentVersion\Image File Execution Options\WerFault.exe`
e definir o valor Debugger apontando para um executável malicioso. Como
consequência, quando o sistema invoca o WerFault (gerenciador de erros),
o Windows executa o código do invasor como se fosse o depurador do
processo, concedendo privilégios de sistema. Em resumo, a falha no
serviço de erros permite que um invasor local registre um debugger
malicioso e obtenha shell com privilégios de SYSTEM.

### Impacto

A exploração dessa falha dá ao invasor um shell com privilégios de
SYSTEM. Na prática, isso equivale a controle total sobre o sistema
alvo. Com esses privilégios, o atacante pode instalar backdoors,
mover-se lateralmente, criptografar arquivos (ransomware) e efetuar
qualquer ação privilegiada sem restrições. De fato, evidências apontam
que grupos de ransomware (como Black Basta) têm aproveitado essa
vulnerabilidade para elevar privilégios em máquinas comprometidas.

### Exploração

Para explorar, o atacante registra a chave de depuração maliciosa em
Image File Execution Options\WerFault.exe, conforme descrito. Como a
chave pai não impõe controle de acesso, o serviço WER (ao detectar uma
falha no sistema) executa o executável especificado em Debugger. Assim,
o código do invasor roda como SYSTEM, dando-lhe acesso completo. O
exploit foi usado como zero-day: ferramentas de análise mostraram que
variantes do código foram compiladas antes mesmo da divulgação pública,
indicando exploração ativa antes da correção.

### Prevenção

- **Aplicar o patch de março de 2024:** instalar imediatamente a
  atualização de segurança do Windows (Patch Tuesday de março/2024) que
  corrige o problema no serviço WER.
- **Monitoração e boas práticas:** após a aplicação do patch, monitorar
  eventos suspeitos no registro, especialmente alterações em Image File
  Execution Options. Seguir diretrizes de segurança recomendadas (por
  exemplo, da CISA): conceder somente privilégios mínimos aos usuários,
  restringir contas administrativas e bloquear canais de exfiltração.

## Referências

- Microsoft Security Response Center. CVE-2024-35250: Windows Kernel
  Streaming Driver Elevation of Privilege Vulnerability.
  https://msrc.microsoft.com/update-guide/vulnerability/CVE-2024-35250
- The Hacker News. New Windows Vulnerability (ks.sys) Allows Hackers to
  Gain SYSTEM Privileges.
  https://thehackernews.com/2024/06/new-windows-kernel-bug-exploited-in.html
- Core Security. Análise da CVE-2024-35250 (ks.sys), consultada para a
  descrição da exploração via IOCTL e substituição de token.
- Microsoft Security Update Guide. CVE-2023-21768: Windows Ancillary
  Function Driver for WinSock Elevation of Privilege Vulnerability.
  https://msrc.microsoft.com/update-guide/vulnerability/CVE-2023-21768
- BleepingComputer. AFD.sys exploited in the wild to elevate Windows
  privileges.
  https://www.bleepingcomputer.com/news/microsoft/windows-afd-driver-zero-day-exploited/
- SentinelOne. Análise da CVE-2023-21768 (afd.sys), consultada para o
  impacto e as mitigações temporárias.
- Microsoft Patch Tuesday, março 2024. CVE-2024-26169: Windows Error
  Reporting Service Elevation of Privilege Vulnerability.
  https://msrc.microsoft.com/update-guide/vulnerability/CVE-2024-26169
- Qualys Threat Research Unit. Analysis of WER Privilege Escalation
  Vulnerability CVE-2024-26169.
  https://blog.qualys.com/vulnerabilities-threat-research/2024/03/12/windows-wer-zero-day-analysis
- Secnap. Análise da CVE-2024-26169 (WER), consultada para o uso por
  grupos de ransomware e a exploração como zero-day.
- CISA (Cybersecurity and Infrastructure Security Agency). Known
  Exploited Vulnerabilities Catalog.
  https://www.cisa.gov/known-exploited-vulnerabilities-catalog
