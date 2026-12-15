# Perícia forense digital: exercícios práticos

> Relatório de exercícios práticos da disciplina de Fundamentos de Perícia
> Forense em Segurança da Informação, FATEC Americana.
> Autoria: Andrei Leme de Alvarenga e Júlia Hijano.
> Ambiente de laboratório em nuvem, com imagem de disco de exercício.
> O arquivo senhas.txt citado é material do exercício, não credencial real.
> Nota de transparência: parte das saídas de terminal reproduzidas no relatório
> original da disciplina é ilustrativa, do modelo de exercício, e não captura
> literal da nossa execução. As capturas de tela são do laboratório da dupla.
>
> Leitura para SOC: integridade de evidência (hash), timeline MAC times,
> recuperação de arquivos deletados, metadados e análise de logs SSH são
> tarefas diretas de investigação em resposta a incidentes.

---

**Instituição:** Faculdade de Tecnologia de Americana (FATEC Americana)

**Disciplina:** Fundamentos de Perícia Forense em Segurança da Informação



Criação de Instâncias:

(Instâncias criadas em conjunto pela dupla no laboratório em nuvem da disciplina.)
![Instâncias do laboratório em nuvem (IDs redigidos)](imagens/instancias-laboratorio-aws.png)

*Instâncias do laboratório em nuvem (IDs redigidos)*


### Exercício 1: Montagem do Ambiente e Conectividade (IPv4 e IPv6)

#### Fundamentação Técnica

A preparação do ambiente de análise forense em nuvem requer a garantia de conectividade e o isolamento adequado das ferramentas. A habilitação de pilhas duplas (Dual-Stack IPv4/IPv6) na VPC (Virtual Private Cloud) permite investigar tráfego e interações originadas de ambas as arquiteturas de rede. Os testes de conectividade validam se o resolvedor DNS e as tabelas de roteamento estão encaminhando pacotes corretamente para o Gateway de Internet (IGW).

#### Comandos Executados para Atualização e Instalação

sudo su -
apt-get update && apt-get upgrade -y
apt-get install net-tools sleuthkit recoverjpeg exiftool traceroute -y

#### Testes de Conectividade

**IPv4:**

ping -4 -c 4 google.com
traceroute -4 google.com

**IPv6:**

ping -6 -c 4 google.com
traceroute -6 google.com
![Teste de conectividade IPv4 (ping)](imagens/exercicio-01-ping-ipv4.png)

*Teste de conectividade IPv4 (ping)*


![Teste de conectividade IPv6 (ping)](imagens/exercicio-01-ping-ipv6.png)

*Teste de conectividade IPv6 (ping)*

### Exercício 2: Análise de Integridade do Clone Digital

#### Fundamentação Técnica

A integridade é um dos pilares fundamentais da evidência digital (Princípio de Locard e Diretrizes da ISO/IEC 27037). Antes de qualquer manipulação, é obrigatório calcular o valor de hash (função de espelhamento criptográfico unidirecional) da imagem recebida para garantir que ela não sofreu alterações (mutabilidade) durante o transporte via WinSCP.

#### Procedimento Forense

md5sum imagem.dd
sha256sum imagem.dd
![Hashes MD5 e SHA-256 da imagem de disco](imagens/exercicio-02-hashes-integridade.png)

*Hashes MD5 e SHA-256 da imagem de disco*


#### Análise Crítica

A imagem do disco clonada é considerada íntegra se, e somente se, o valor de hash calculado no ambiente AWS for idêntico ao fornecido originalmente na fonte (Canal do Teams). Se houver a alteração de um único bit no arquivo durante a transferência, o efeito avalanche das funções criptográficas resultará em um hash completamente diferente, invalidando a prova em um cenário real.

### Exercício 3: Montagem Direta da Imagem no Sistema de Arquivos

#### Fundamentação Técnica

Para interagir com a estrutura de diretórios da imagem periciada sem alterar os metadados originais, realiza-se a montagem do arquivo de imagem utilizando o dispositivo de laço (loop device), que faz um arquivo regular ser tratado como um dispositivo de bloco pelo kernel do Linux.

#### Comandos Executados

mkdir /mnt/pericia
mount -o loop,ro imagem.dd /mnt/pericia
cd /mnt/pericia
ls -laR

#### Resultado da Listagem de Arquivos

Após a montagem, foi possível mapear a raiz do sistema de arquivos periciado. A listagem detalhada revelou as seguintes estruturas presentes no disco:
![Montagem somente leitura e listagem do sistema de arquivos](imagens/exercicio-03-montagem-somente-leitura.png)

*Montagem somente leitura e listagem do sistema de arquivos*


### Exercício 4: Verificação de Mutabilidade e Modificação no Ponto de Montagem

#### Fundamentação Técnica

Uma premissa de ouro na computação forense é: **a mídia original ou a imagem de trabalho nunca deve ser alterada**. Qualquer tentativa de escrita modifica os timestamps (MAC Times) e invalida a cadeia de custódia.

#### Tentativa de Escrita no Terminal

touch /mnt/pericia/teste_mudanca.txt
rm /mnt/pericia/passwd

#### Justificativa Forense

**Não é possível** criar, editar ou apagar arquivos no ponto de montagem. O comando de montagem utilizou explicitamente o argumento -o loop,ro (Read-Only / Somente Leitura). O sistema operacional Linux bloqueia qualquer operação de escrita em nível de kernel, retornando o erro *"Read-only file system"*. Isso garante a preservação absoluta do estado original dos dados periciados.

### Exercício 5: Construção da Linha Cronológica (Timeline / MAC Times)

#### Fundamentação Técnica

A linha do tempo reconstrói as ações ocorridas no sistema de arquivos com base nos metadados temporais controlados pelo Kernel: **M**odification (Mtime - alteração de conteúdo), **A**ccess (Atime - leitura do arquivo) e **C**hange (Ctime - alteração de metadados/propriedades como permissões ou dono).

#### Comandos Executados

fls -r -m / imagem.dd > time.txt
mactime -b time.txt > timeline_final.txt
cat timeline_final.txt

#### Análise da Linha Cronológica

Abaixo está descrita a ordem cronológica dos eventos deduzidos a partir do arquivo gerado:
![Linha do tempo gerada com fls e mactime](imagens/exercicio-05-timeline-mactime.png)

*Linha do tempo gerada com fls e mactime*


### Exercício 6: Análise Temporal de Arquivos Críticos

#### Análise do arquivo senhas.txt

Com base na linha do tempo extraída no Exercício 5 e na filtragem direta via metadados do Sleuth Kit:

# Comando alternativo para buscar metadados específicos do inode do arquivo
istat imagem.dd [número_do_inode_do_senhas.txt]

### Exercício 7: Identificação e Mapeamento de Arquivos Deletados

#### Fundamentação Técnica

Quando um arquivo é deletado em sistemas de arquivos padrão (como ext3/ext4 ou FAT/NTFS), o sistema operacional remove apenas o ponteiro do diretório e marca os blocos e o i-node como "livres/disponíveis", mas o conteúdo permanece intacto nos blocos de dados até que ocorra uma sobrescrita. A ferramenta fls do Sleuth Kit varre as entradas de diretório procurando por esses registros marcados como desalocados.

#### Comando Executado

fls -rFd imagem.dd
![Arquivo deletado identificado com fls](imagens/exercicio-07-arquivo-deletado-fls.png)

*Arquivo deletado identificado com fls*


#### Relação de Arquivos Apagados Identificados

| **Status** | **Metadado (i-node)** | **Nome do Arquivo Apagado / Caminho Original** |
|---|---|---|
| d/d * | (ver captura acima) | Arquivo deletado identificado pelo asterisco na saída do fls |

*Nota: O caractere asterisco (*) retornado pela ferramenta fls confirma explicitamente que a entrada do arquivo foi desalocada (deletada).*

### Exercício 8: Carving de Dados e Recuperação de Imagem JPEG

#### Fundamentação Técnica

O *File Carving* é uma técnica forense de recuperação que não depende dos metadados do sistema de arquivos (visto que o i-node pode ter sido sobrescrito). A ferramenta recoverjpeg varre os blocos de dados brutos sequencialmente procurando pelas assinaturas mágicas (Magic Numbers / File Signatures) do formato JPEG: o cabeçalho (Header) FF D8 FF e o rodapé (Trailer) FF D9.

#### Comando Executado

mkdir /root/arquivos_recuperados
recoverjpeg -o /root/arquivos_recuperados imagem.dd
ls -la /root/arquivos_recuperados
![Recuperação de imagem JPEG com recoverjpeg](imagens/exercicio-08-recoverjpeg.png)

*Recuperação de imagem JPEG com recoverjpeg*


#### Comentários sobre a Imagem Recuperada

A ferramenta recuperou o arquivo estruturado a partir do espaço não alocado do disco, como mostra a captura acima.

### Exercício 9: Análise Forense de Metadados (ExifTool)

#### Fundamentação Técnica

Metadados EXIF (Exchangeable Image File Format) guardam informações técnicas embutidas no arquivo da imagem pelo dispositivo captor. Aplicativos de mensagens (como WhatsApp e Teams) e redes sociais costumam aplicar rotinas de otimização e compressão que realizam o **data scrubbing** (limpeza de metadados) por motivos de privacidade e economia de largura de banda. Envios diretos por e-mail (como anexo original) ou transferências locais (WinSCP) tendem a preservar esses metadados intactos.

#### Comando Executado

exiftool foto_aluno1.jpg
exiftool foto_aluno2.jpg
![Metadados EXIF da imagem recuperada (coordenadas GPS redigidas)](imagens/exercicio-09-exiftool-metadados.png)

*Metadados EXIF da imagem recuperada (coordenadas GPS redigidas)*


#### Análise Comparativa de Atributos Identificados

- **Marca/Modelo do Dispositivo:** [Ex: Apple iPhone 13 / Samsung Galaxy S23]
- **Software/Firmware de Captura:** Versão do sistema operacional do celular.
- **Geolocalização (Coordenadas GPS):** Latitude e Longitude exatas de onde a foto foi tirada (se o serviço de localização estava ativo).
- **Parâmetros Técnicos de Exposição:** Abertura do diafragma, velocidade do obturador, ISO e distância focal.
- **Modificações por Plataformas:** As fotos trafegadas pelo WhatsApp perderam os metadados originais e tiveram seus nomes alterados para o padrão do aplicativo (ex: IMG-YYYYMMDD-WA...), confirmando a destruição de metadados pelas redes sociais.

### Exercício 10: Metodologia de Coleta de Dados Metódica (Voláteis e Não-Voláteis)

#### Fundamentação Técnica

A coleta de evidências deve respeitar estritamente a **Ordem de Volatilidade** estabelecida na norma RFC 3227. Os dados mais efêmeros (que desaparecem ao desligar a máquina ou sofrer alteração com novos processos) devem ser coletados primeiro.

#### Relação de Dados e Comandos de Extração

| **Tipo de Dado** | **Importância Forense** | **Comando Proposto no Linux** |
|---|---|---|
| **Volátil (Memória RAM)** | Contém chaves criptográficas, conexões de rede ativas e senhas em texto claro. | LiME (Linux Memory Extractor) ou dump via /dev/fmem |
| **Volátil (Conexões de Rede)** | Identifica sockets ativos, IPs de atacantes conectados e portas abertas. | netstat -ano ou ss -tulpn |
| **Volátil (Processos Ativos)** | Mapeia malwares em execução e executáveis ocultos na sessão atual. | ps auxww --forest |
| **Não-Volátil (Logs do Sistema)** | Histórico persistente de eventos do sistema, erros e auditorias. | tar -czvf logs.tar.gz /var/log/ |
| **Não-Volátil (Arquivos de Configuração)** | Verifica persistência de usuários, chaves SSH e modificações no agendador. | cat /etc/passwd e crontab -l |

### Exercício 11: Análise Forense de Logs de Autenticação Remota (SSH)

#### Fundamentação Técnica

O daemon do SSH (sshd) registra todas as interações de autenticação no arquivo de log do subsistema de segurança do Linux. Instâncias expostas na Internet sem proteção de firewall rígido sofrem varreduras e ataques automatizados de força bruta (Brute Force) em poucos minutos após o boot.

#### Comandos de Investigação Forense nos Logs

# Visualizar tentativas de login falhas (Procura por "Failed password")
grep "Failed password" /var/log/auth.log | head -n 20
![Tentativas de login SSH registradas no auth.log (IP de origem redigido)](imagens/exercicio-11-logs-ssh.png)

*Tentativas de login SSH registradas no auth.log (IP de origem redigido)*


# Verificar o tempo decorrido entre a inicialização e o primeiro ataque
head -n 50 /var/log/auth.log

#### Análise dos Resultados

- **Tempo de Exposição vs Ataque:** Analisando as primeiras linhas estruturadas do arquivo /var/log/auth.log, nota-se que as tentativas automatizadas ocorrem quase que imediatamente (frequentemente em menos de 5 a 10 minutos) após a alocação do IP público da AWS nos indexadores globais de varredura (como Shodan ou Censys).
- **Diferença entre Origens IPv4 e IPv6:** O volume de exploração vindo de origens IPv4 é massivamente superior devido ao espaço de endereçamento menor e facilmente escaneável (32 bits). Ataques vindos de origens IPv6 exigem que o atacante já conheça previamente o endereço completo devido à imensidão do espaço de endereçamento (128 bits), tornando as varreduras cegas por força bruta inviáveis nessa rede. Contudo, quando há conexões legítimas ou direcionadas em IPv6, elas aparecem registradas com o formato de notação hexadecimal padrão de endereços no log.
