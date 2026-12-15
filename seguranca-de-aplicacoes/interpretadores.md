# Segurança em interpretadores: ataques e mitigações

> Estudo da FATEC Americana sobre ataques a interpretadores de linguagens
> como Python e JavaScript, com casos reais, consequências e estratégias
> de mitigação.
>
> Leitura para SOC: execução de código via interpretador é um dos
> caminhos mais curtos entre uma entrada não confiável e o controle do
> servidor. Para quem monitora, os sinais estão no processo filho
> inesperado, no comando executado pelo usuário da aplicação e no
> comportamento fora do padrão do serviço web.

---

## Casos reais de ataques

### Pickle em Python

O módulo `pickle` pode executar código malicioso ao desserializar objetos
não confiáveis. O exemplo abaixo, ao ser carregado, executa o comando
`ls` no sistema:

```python
pickle.loads(b"cos\nsystem\n(S'ls'\ntR.")
```

A lição é direta: dado serializado vindo de fora nunca deve ser
desserializado com um formato capaz de executar código.

### Eval em JavaScript e Python

A função `eval()` executa código a partir de strings. Se a string puder
ser manipulada por usuários, o resultado é execução arbitrária de
comandos com as permissões do processo.

### Prototype Pollution em JavaScript

A poluição de protótipo modifica os protótipos de objetos base e afeta o
comportamento global da aplicação. Exemplo real: a CVE-2019-10744, na
biblioteca lodash.

### REPL mal protegido

Terminais interativos expostos em servidores web podem permitir execução
remota não autorizada. Console de depuração esquecido em produção é
porta aberta.

### SSTI (Server-Side Template Injection)

Motores de template como o Jinja2, quando recebem entrada do usuário sem
tratamento, podem ser manipulados para expor dados ou executar comandos
no servidor.

## Ameaças e consequências

- **Execução remota de código:** controle total do sistema pelo invasor.
- **Injeção de código:** alteração da lógica da aplicação, com
  comprometimento de dados e de segurança.
- **Elevação de privilégios:** execução com permissões superiores às do
  usuário.
- **Vazamento de informações:** exposição de senhas, arquivos de
  configuração e chaves.
- **DoS:** consumo excessivo de recursos, travando o sistema.
- **Pollution:** alteração de comportamentos padrão em JavaScript,
  prejudicando a lógica da aplicação.

## Estratégias de mitigação

- **Sandboxing:** containers Docker, ambientes virtuais ou ferramentas
  como AppArmor para conter o processo.
- **Validação de entrada:** sanitizar dados antes de qualquer execução,
  usando bibliotecas seguras.
- **Restrição de funções:** desabilitar `eval()`, `exec()` e similares.
- **Permissões do sistema operacional:** executar com usuário restrito,
  com chroot e ACLs.
- **Monitoramento:** auditd, Wazuh e logs em tempo real para detectar
  comportamento anômalo do interpretador.
- **Atualizações:** manter interpretadores e dependências atualizados
  constantemente.

## Leitura defensiva

- **Entrada não confiável nunca vira código:** pickle, eval e template
  com entrada do usuário são o mesmo erro em roupas diferentes. A
  correção começa na revisão de código e na escolha de formatos seguros
  de serialização.
- **Contenção limita o estrago:** sandbox, usuário restrito e AppArmor
  não impedem a exploração, mas decidem se ela vira comprometimento do
  servidor inteiro ou só de um processo isolado.
- **Monitoramento fecha o ciclo:** processo da aplicação gerando shell,
  lendo arquivo de configuração ou abrindo conexão de saída inesperada
  são detecções clássicas de SOC para esse tipo de ataque.
- **Dependência também é superfície:** a CVE-2019-10744 mostra que a
  falha pode estar numa biblioteca popular. Inventário e atualização de
  dependências fazem parte da defesa.

## Referências

- Python documentation, pickle: https://docs.python.org/3/library/pickle.html
- OWASP, Injection: https://owasp.org/www-community/attacks/Code_Injection
- Lodash, CVE-2019-10744: https://nvd.nist.gov/vuln/detail/CVE-2019-10744
- Docker documentation: https://docs.docker.com/
- AppArmor security profiles: https://wiki.ubuntu.com/AppArmor
- Flask e Jinja2, segurança: https://jinja.palletsprojects.com/en/latest/security/
