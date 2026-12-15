# Modelagem de ameaças com STRIDE: banco digital FinBank (estudo de caso)

> Trabalho acadêmico da FATEC Americana de modelagem de ameaças aplicada
> a uma plataforma bancária digital fictícia. Nenhum dado real é usado.
>
> Leitura para SOC: o registro de ameaças STRIDE com contramedidas mapeadas
> mostra onde a detecção precisa existir antes do incidente acontecer.

---

**Integrantes:** Andrei Leme de Alvarenga
 **Data:** 06/10/2026
**1. Propriedades de segurança por ativo**

C = confidencialidade, I = integridade, D = disponibilidade, A = autenticidade, R = rastreabilidade. Foram marcadas apenas as propriedades predominantes em cada ativo.

| **ID** | **Ativo** | **C** | **I** | **D** | **A** | **R** |
|---|---|---|---|---|---|---|
| A01 | Credenciais dos clientes | X |  |  | X |  |
| A02 | Dados pessoais dos clientes | X |  |  |  |  |
| A03 | Dados das contas bancárias | X | X |  |  |  |
| A04 | Saldo das contas | X | X |  |  |  |
| A05 | Histórico de transações | X | X |  |  | X |
| A06 | Favorecidos cadastrados |  | X |  | X | X |
| A07 | Tokens e sessões autenticadas | X |  |  | X |  |
| A08 | Informações de dispositivos cadastrados |  | X |  | X |  |
| A09 | Comprovantes de operações |  | X |  | X | X |
| A10 | Logs de auditoria |  | X |  |  | X |
| A11 | Disponibilidade da plataforma |  |  | X |  |  |
| A12 | Privilégios administrativos | X | X |  |  | X |
| A13 | Integridade das transações financeiras |  | X |  | X | X |
| A14 | Dados utilizados pelo sistema antifraude | X | X | X |  |  |

### 2. Diagrama de Fluxo de Dados (DFD)

[Inserir aqui a imagem do DFD]

**Diagrama de fluxo de dados (DFD) da plataforma FinBank** (descrito no texto; a figura original não está reproduzida aqui). As linhas e os círculos vermelhos indicam os limites de confiança: L1 (Internet → banco), L2 (API Gateway → rede interna), L3 (Aplicação → Core Banking), L4 (Aplicação → Sistema PIX), L5 (Aplicação → Antifraude) e L6 (Aplicação → bancos de dados).

### 3. Registro das ameaças (STRIDE)

| **ID** | **Elemento do DFD** | **STRIDE** | **Ameaça** | **Ativo afetado** | **Impacto** |
|---|---|---|---|---|---|
| T01 | Cliente → Gateway / P1 | S | Atacante usa credencial vazada, phishing ou credential stuffing para entrar como o cliente | A01, A07 | Conta tomada, operações em nome do cliente |
| T02 | Aplicativo mobile | S | App falso ou dispositivo emulado que burla a checagem de dispositivo cadastrado | A08, A01 | Contorna um fator de confiança, abre caminho para fraude |
| T03 | Sessões (D2) | S | Roubo e reuso de token de sessão (malware, XSS, token vazado em log) | A07 | Acesso sem precisar de senha nem MFA |
| T04 | Serviço de SMS | S | SIM swap ou interceptação do SMS para obter o código de verificação | A01 | MFA quebrado |
| T05 | P3 Transferência | T | Valor ou conta destino alterados na requisição, no trânsito ou no cliente | A13, A04 | Desvio de dinheiro |
| T06 | P5 Favorecidos | T | Sessão sequestrada cadastra ou altera favorecido | A06 | Desvios futuros que parecem legítimos |
| T07 | P4 → Sistema PIX (L4) | T | Replay ou alteração da mensagem enviada ao PIX | A13 | PIX duplicado ou desviado, difícil de reverter |
| T08 | D2 (L6) | T | SQL injection ou acesso direto ao banco alterando dispositivos, sessões ou favorecidos | A06, A08, A07 | Quebra dos controles que dependem desses dados |
| T09 | P3 e P4 | R | Cliente nega a operação e não há evidência forte do contrário | A05, A13 | Prejuízo e disputa jurídica |
| T10 | D4 Logs | R | Admin ou atacante apaga ou altera registros | A10 | Perda do rastro, nada mais se prova |
| T11 | P2 Consultar conta | I | Falha de autorização por objeto (IDOR): trocar o ID na API e ver a conta de outro cliente | A03, A04, A05 | Vazamento de dados financeiros |
| T12 | Internet → Gateway (L1) | I | TLS fraco, downgrade ou MITM em rede pública | A02, A07, A09 | Captura de dados e tokens |
| T13 | D1 e D3 | I | Vazamento por backup sem criptografia, dump ou conta de serviço comprometida | A02, A03 | Vazamento em massa e problema com a LGPD |
| T14 | P7 / D4 Logs | I | Logs com senha, token ou CPF completo | A10, A01, A07 | O log vira fonte de ataque |
| T15 | API Gateway | D | Flood de requisições ou DDoS | A11 | Clientes sem acesso |
| T16 | P1 Autenticar | D | Serviço de autenticação fora do ar ou bloqueio em massa de contas por tentativas | A11, A01 | Ninguém consegue logar |
| T17 | P6 / Antifraude (L5) | D | Antifraude indisponível: o sistema libera sem análise ou bloqueia tudo | A14, A13 | Fraude passa ou operação legítima para |
| T18 | Administrador de sistemas | E | Privilégio técnico usado para alterar saldo ou transação, ou ler dados | A12, A04, A13 | Fraude interna, difícil de detectar |
| T19 | Portal / API | E | Analista de atendimento ou cliente executa função que não é sua, como transferência ou endpoint administrativo | A12 | Operação indevida |

### 4. Contramedidas

| **Ameaça** | **Contramedida** | **Objetivo de segurança** |
|---|---|---|
| T01 | MFA, bloqueio progressivo e rate limit de login, detecção de credential stuffing | Autenticidade |
| T02 | Atestação do app (Play Integrity / App Attest), certificate pinning, verificação do dispositivo cadastrado | Autenticidade |
| T03 | Token curto e rotacionado, cookie HttpOnly e Secure, vínculo ao dispositivo, reautenticação em operação sensível | Confidencialidade, autenticidade |
| T04 | Preferir app autenticador ou biometria ao SMS, alerta de troca de chip, limite após troca de número | Autenticidade |
| T05 | TLS, assinatura da requisição, validação no servidor, confirmação mostrando os dados ao cliente | Integridade |
| T06 | MFA para cadastrar favorecido, período de espera ou limite para favorecido novo, notificação ao cliente | Integridade, rastreabilidade |
| T07 | mTLS, assinatura digital da mensagem, nonce e timestamp, idempotência | Integridade |
| T08 | Prepared statements, conta de serviço com menor privilégio, segmentação de rede, auditoria de acesso ao banco | Integridade |
| T09 | Log com timestamp, ID do dispositivo, IP e fator usado, mais assinatura da transação e comprovante | Rastreabilidade |
| T10 | Logs enviados a SIEM ou armazenamento imutável, hash encadeado, acesso separado dos admins | Integridade, rastreabilidade |
| T11 | Checar o dono do recurso em toda requisição, IDs não sequenciais, teste de autorização | Confidencialidade |
| T12 | TLS 1.2 ou superior, HSTS, pinning no app, desativar cifras fracas | Confidencialidade, integridade |
| T13 | Criptografia em repouso, chaves em HSM ou KMS, backup cifrado, menor privilégio | Confidencialidade |
| T14 | Política de log que proíbe dado sensível, mascaramento, revisão periódica | Confidencialidade |
| T15 | WAF, rate limiting, proteção anti-DDoS, escalabilidade | Disponibilidade |
| T16 | Redundância, bloqueio temporário (não permanente) por conta e IP, monitoramento | Disponibilidade |
| T17 | Timeout com modo degradado definido (limites menores, retenção para análise posterior), alta disponibilidade | Disponibilidade, integridade |
| T18 | Segregação de funções, PAM com aprovação e gravação de sessão, alerta de uso de privilégio | Menor privilégio, rastreabilidade |
| T19 | RBAC com negação por padrão, testes de autorização, endpoints administrativos separados e acessíveis só pela rede corporativa com MFA | Autorização |

### 5. Questões para discussão

**1. Qual é o ponto de entrada mais crítico da plataforma?**
 O API Gateway. Todo o tráfego externo passa por ele, e o login (P1) é o alvo mais óbvio logo atrás.

**2. Qual fluxo de dados possui maior impacto financeiro caso seja manipulado?**
 A instrução de transferência ou PIX (P3 e P4 até o Core e o PIX). O PIX é instantâneo e difícil de reverter.

**3. Como um atacante poderia tentar assumir a identidade de um cliente?**
 Por phishing, credential stuffing com senha vazada, roubo de token, SIM swap, app falso, malware no celular ou engenharia social com o atendimento.

**4. O que poderia ocorrer se um atacante conseguisse alterar os dados de uma transferência?**
 O dinheiro iria para outra conta ou com outro valor. Se a alteração acontecer antes da assinatura e da análise antifraude, a operação passa como legítima.

**5. Como provar que determinado cliente efetivamente realizou uma operação?**
 Juntando evidências: log com timestamp, dispositivo, IP e fator de autenticação usado e, melhor ainda, assinatura da transação com chave guardada no dispositivo. Nenhuma prova é absoluta se a conta foi tomada.

**6. Quais informações não deveriam aparecer nos logs?**
 Senha, código de MFA, token de sessão, número completo do cartão, CVV, chaves e corpo completo de requisição. CPF e dados pessoais só quando necessário, e mascarados.

**7. O que ocorreria se o serviço de autenticação ficasse indisponível?**
 Ninguém novo conseguiria logar, e as sessões ativas só durariam até o token expirar. O sistema deve falhar fechado (negar) e nunca liberar acesso sem autenticar.

**8. O que ocorreria se o sistema antifraude estivesse indisponível?**
 Haveria um dilema entre liberar tudo (risco de fraude) e bloquear tudo (clientes prejudicados). A melhor saída é um modo degradado: limites menores, operações de alto valor ou favorecido novo retidas ou com MFA extra, e análise depois.

**9. Um funcionário de atendimento deveria conseguir realizar uma transferência?**
 Não. O enunciado já proíbe, e isso é segregação de funções. O atendimento consulta e bloqueia, nada mais.

**10. Um administrador de infraestrutura deveria conseguir alterar o saldo de uma conta?**
 Não. Ele administra a infraestrutura, mas não deve ter autorização funcional financeira. Acesso direto ao banco precisa de PAM, aprovação e auditoria.

**11. Quais processos deveriam utilizar autenticação adicional?**
 Login em dispositivo novo, transferência e PIX acima de um limite, cadastro de favorecido, troca de senha, e-mail ou telefone, desbloqueio de cartão e acessos administrativos.

**12. Qual seria o impacto da exposição de tokens de sessão?**
 O atacante age como o cliente, sem senha nem MFA, até o token expirar. Por isso o token deve ser curto, vinculado ao dispositivo, com reautenticação para operações sensíveis.

**13. Como um atacante poderia explorar o cadastro de favorecidos?**
 Com a conta tomada, cadastra uma conta de laranja (ou troca os dados de um favorecido existente) e transfere depois. A defesa é MFA, período de espera e aviso ao cliente.

**14. Quais operações deveriam possuir maior nível de rastreabilidade?**
 Login e MFA, troca de senha, cadastro de favorecido, transferência e PIX, alteração cadastral, bloqueios e liberações do antifraude, acessos administrativos e consultas de funcionários a dados de clientes.

**15. Quais limites de confiança apresentam maior risco para a instituição?**
 O L1, pela exposição direta à internet. Em seguida o L4 e o L3, porque do outro lado está o dinheiro e o PIX não costuma ser revertido. O L2 vale como segunda barreira.
