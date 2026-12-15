# Plano de continuidade de negócio (PCN) em interrupção crítica

> Trabalho acadêmico da FATEC Americana sobre continuidade de negócio,
> aplicado a um cenário fictício de interrupção em provedor de telecom.
> Autoria: Andrei Leme de Alvarenga e Júlia Hijano.
>
> Leitura para SOC: RTO, MTD, gestão e comunicação de crise são o outro lado
> da resposta a incidentes; o SOC detecta e contém, a continuidade mantém
> a operação de pé.

---

### 1. Definição da Estratégia de Continuidade

#### Quais estratégias deveriam ser estabelecidas?

A empresa deveria ter uma estrutura de continuidade baseada principalmente em **redundância e recuperação rápida**.

Entre as principais medidas:
- Ter mais de uma rota de fibra para as cidades atendidas.
- Utilizar equipamentos de rede redundantes.
- Ter links de operadoras diferentes.
- Possuir geradores, nobreaks e baterias para casos de falta de energia.
- Manter fornecedores alternativos para equipamentos e serviços críticos.
- Ter equipes técnicas de plantão e contatos atualizados.
- Manter sistemas de monitoramento funcionando mesmo durante uma falha.
- Ter procedimentos definidos para ativar os recursos de emergência.

#### Como reduzir a dependência de recursos e fornecedores críticos?

A empresa deve evitar depender de apenas um recurso ou fornecedor.

Por exemplo, se uma cidade depende de uma única rota de fibra, deve existir uma segunda rota por um caminho diferente. O mesmo vale para fornecedores: a empresa deve ter alternativas previamente contratadas ou homologadas.

Também seria importante manter peças de reposição em locais estratégicos e ter equipes técnicas em mais de uma região.

#### Quais serviços devem ser priorizados?

Os serviços essenciais devem receber prioridade máxima, principalmente:
- Hospitais e serviços de saúde.
- Órgãos públicos.
- Empresas que dependem da Internet para operações críticas e pagamentos.
- Outros clientes corporativos.
- Clientes residenciais.

A prioridade não deve ser apenas pela quantidade de clientes, mas pelo impacto que a interrupção causa.

#### Quais são os principais trade-offs?

Quanto maior a redundância, maior o custo.

Uma infraestrutura com várias operadoras, rotas diferentes, equipamentos reserva e energia de emergência é mais cara, mas reduz bastante o tempo de recuperação.

Por outro lado, economizar nesses recursos pode deixar a empresa mais vulnerável a uma interrupção prolongada.

Portanto, os maiores investimentos devem ser feitos nos serviços que possuem maior impacto e que precisam cumprir o **RTO de 2 horas**.

#### As estratégias atendem aos RTOs?

Podem atender, desde que a empresa já tenha os recursos preparados e tenha realizado testes.

Para recuperar um serviço em até 2 horas, não dá para começar a procurar equipamentos, fornecedores e equipes somente depois que o problema acontece. As alternativas precisam estar prontas para serem ativadas rapidamente.

#### Estratégia recomendada

A melhor estratégia para o cenário seria combinar:

**redundância de rede + rotas físicas diferentes + fornecedores alternativos + energia de emergência + equipes de plantão + monitoramento + procedimentos de recuperação testados.**

Dessa forma, a empresa aumenta bastante a chance de recuperar os serviços críticos dentro das 2 horas previstas no RTO.

## 2. Desenvolvimento e Acionamento dos Planos

### Plano de Continuidade Operacional (PCO)

**Objetivo:** manter o funcionamento dos serviços mais importantes durante a interrupção.

**Principais ações:**
- identificar quais cidades e clientes foram afetados;
- ativar links e rotas alternativas;
- priorizar hospitais e serviços essenciais;
- deslocar equipes técnicas;
- acionar fornecedores;
- acompanhar a situação em tempo real.

**Responsáveis:** equipes de infraestrutura, NOC, gestores de operação e continuidade.

**Acionamento:** quando houver uma interrupção relevante ou risco de ultrapassar o RTO.

**Relação com os outros planos:** trabalha junto com o PRD, a Gestão de Crise e a Comunicação.

### Plano de Recuperação de Desastres (PRD/DRP)

**Objetivo:** recuperar a infraestrutura que apresentou falha.

**Principais ações:**
- identificar a causa;
- substituir equipamentos;
- ativar infraestrutura de backup;
- recuperar links e sistemas;
- testar os serviços;
- voltar gradualmente à operação normal.

**Responsáveis:** infraestrutura, engenharia de redes, segurança da informação e fornecedores.

**Acionamento:** quando a infraestrutura crítica precisar ser recuperada.

**Relação:** fornece a recuperação técnica necessária para o PCO funcionar.

### Plano de Gestão de Crise

**Objetivo:** coordenar a empresa durante uma situação grave.

**Principais ações:**
- declarar a situação de crise;
- definir quem ficará responsável pelas decisões;
- estabelecer prioridades;
- liberar recursos emergenciais;
- coordenar as equipes;
- acompanhar os impactos;
- decidir quando a crise termina.

**Responsáveis:** direção e gestores das áreas envolvidas.

**Acionamento:** quando houver várias cidades afetadas, serviços críticos indisponíveis, impacto em hospitais, repercussão pública ou risco regulatório.

**Relação:** coordena os demais planos.

### Plano de Comunicação de Crise

**Objetivo:** manter clientes e demais interessados informados.

**Principais ações:**
- informar que existe uma interrupção;
- informar as regiões afetadas;
- divulgar atualizações periódicas;
- orientar clientes críticos;
- responder aos órgãos competentes;
- monitorar redes sociais;
- informar quando os serviços forem restaurados.

**Responsáveis:** comunicação, atendimento, jurídico e gestores responsáveis pela crise.

**Acionamento:** assim que o problema tiver impacto relevante.

**Relação:** utiliza as informações fornecidas pelas equipes técnicas e pela gestão de crise.

## 3. Evolução da Crise

Depois de duas horas, a situação ficou mais grave porque os serviços críticos continuam indisponíveis e a causa ainda não foi totalmente identificada.

Além disso, hospitais estão sendo afetados, clientes corporativos estão cobrando os SLAs, o problema começou a repercutir nas redes sociais e um órgão competente pediu informações.

### Quais decisões a liderança deve tomar?

A liderança deve:
- escalar oficialmente a crise;
- reunir os responsáveis das principais áreas;
- priorizar hospitais e outros serviços essenciais;
- liberar recursos extras;
- acionar fornecedores alternativos;
- aumentar o número de equipes técnicas;
- continuar investigando a causa;
- avaliar também a possibilidade de ataque cibernético;
- definir atualizações periódicas sobre a situação.

### O cenário exige escalonamento?

**Sim.**

O problema já afeta várias cidades e serviços críticos, além de envolver hospitais, clientes corporativos, redes sociais e um órgão competente.

Além disso, o RTO de 2 horas para os serviços críticos já está sendo atingido ou ultrapassado.

### Como priorizar os recursos?

Os recursos devem ser direcionados primeiro para os serviços mais críticos.

A ordem sugerida seria:

**Hospitais e serviços essenciais → órgãos públicos → clientes corporativos críticos → demais empresas → clientes residenciais.**

### Como deve ocorrer a comunicação?

A comunicação deve ser centralizada e baseada somente em informações confirmadas.

A empresa deve explicar o que aconteceu, quais regiões foram afetadas, o que está sendo feito e quando será realizada a próxima atualização.

Não deve divulgar uma causa antes de ela ser confirmada.

Hospitais e clientes críticos devem receber atendimento prioritário e comunicação direta.

### Quais contingências devem ser utilizadas?

Para os serviços críticos, a empresa deve ativar:
- rotas alternativas;
- links de backup;
- equipamentos reserva;
- fornecedores alternativos;
- equipes de emergência;
- priorização do tráfego;
- outras formas temporárias de conectividade, quando disponíveis.

## 4. Treinamento e Testes

### Teste de Call Tree

**Objetivo:** verificar se todos os responsáveis podem ser encontrados rapidamente.

**Execução:** uma pessoa inicia o contato e cada participante aciona o próximo da lista.

**Participantes:** gestores, infraestrutura, segurança, continuidade e fornecedores.

**Sucesso:** todos os contatos encontrados dentro do tempo definido.

**Evidências:** horários dos contatos, confirmações e problemas encontrados.

### Teste de Mesa (Tabletop)

**Objetivo:** verificar como os responsáveis tomariam decisões durante uma crise.

**Execução:** apresentar um cenário fictício parecido com o problema das quatro cidades.

**Participantes:** direção, infraestrutura, segurança, comunicação, jurídico e continuidade.

**Sucesso:** responsabilidades claras, decisões rápidas e identificação dos problemas do plano.

**Evidências:** atas, decisões tomadas e relatório final.

### Teste Técnico do PRD

**Objetivo:** verificar se a infraestrutura realmente pode ser recuperada.

**Execução:** simular a perda de equipamentos ou links e executar os procedimentos de recuperação.

**Participantes:** infraestrutura, redes, NOC, segurança e fornecedores.

**Sucesso:** recuperação dentro do RTO e funcionamento correto dos serviços.

**Evidências:** logs, tempos de recuperação e relatórios técnicos.

### Teste de Continuidade Operacional

**Objetivo:** verificar se os serviços mais importantes continuam funcionando durante uma falha.

**Execução:** retirar uma parte da infraestrutura de operação e verificar se as alternativas conseguem manter os serviços.

**Participantes:** operações, infraestrutura, NOC, suporte e continuidade.

**Sucesso:** serviços prioritários mantidos e contingências funcionando.

**Evidências:** registros de disponibilidade, tempos de resposta e incidentes.

### Teste Integrado (Full-Scale)

**Objetivo:** simular uma crise completa.

**Execução:** simular a interrupção nas quatro cidades, com hospitais afetados, clientes cobrando SLA, redes sociais repercutindo o problema e órgão competente solicitando informações.

**Participantes:** direção, infraestrutura, NOC, SOC, segurança, comunicação, jurídico, atendimento e fornecedores.

**Sucesso:** todos os planos funcionando de forma coordenada e os serviços críticos sendo recuperados dentro dos objetivos estabelecidos.

**Evidências:** linha do tempo, logs, decisões, mensagens enviadas e relatório final.

## 5. Manutenção e Melhoria Contínua

Depois de um teste ou incidente real, a empresa deve registrar tudo o que deu errado ou poderia ter funcionado melhor.

### Quais gaps devem ser registrados?

Exemplos:
- contatos desatualizados;
- falta de equipamentos reserva;
- falta de fornecedores alternativos;
- rotas sem redundância;
- demora na recuperação;
- falhas de comunicação;
- falta de clareza sobre responsabilidades;
- falhas no monitoramento.

### Como acompanhar as ações corretivas?

Cada problema deve gerar uma ação com:
- responsável;
- prazo;
- prioridade;
- solução definida;
- forma de verificar se foi realmente corrigido.

### O que pode levar à revisão da estratégia?

A estratégia pode precisar ser alterada quando houver:
- novos riscos;
- mudança de infraestrutura;
- novos clientes críticos;
- mudança de fornecedores;
- alterações regulatórias;
- resultados ruins nos testes;
- incidentes que demonstrem que os planos atuais não são suficientes.

### O que deve ser revisado?

**PCO:** prioridades, equipes e procedimentos.

**PRD:** equipamentos, recuperação, redundância e procedimentos técnicos.

**Gestão de Crise:** responsabilidades, autoridade e critérios de escalonamento.

**Comunicação:** contatos, canais e modelos de comunicação.

### Quando revisar o BIA e a Análise de Riscos?

Devem ser revisados quando ocorrer uma mudança importante no negócio ou quando um incidente mostrar que os impactos ou riscos foram calculados de forma incorreta.

## Desafio Final

Os serviços foram totalmente restabelecidos após **6 horas**.

A direção considerou o resultado um sucesso porque o **MTD/MTPD era de 8 horas**.

Tecnicamente, porém, a situação precisa ser analisada com mais cuidado.

A empresa **não ultrapassou o MTD/MTPD**, porque recuperou os serviços em 6 horas, antes do limite de 8 horas.

Porém, o **RTO dos serviços críticos era de apenas 2 horas**.

Portanto:

**MTD/MTPD: 8 horas → cumprido.**

**RTO dos serviços críticos: 2 horas → não cumprido.**

Então, a empresa conseguiu evitar uma indisponibilidade acima do limite máximo tolerável, mas **não conseguiu cumprir o objetivo de recuperação definido para os serviços críticos**.

Além disso, como hospitais e outros serviços essenciais ficaram afetados, não seria suficiente olhar apenas para o tempo total de 6 horas. Também seria necessário verificar quanto tempo cada serviço crítico levou para voltar.

#### Conclusão

A resposta pode ser considerada parcialmente bem-sucedida, pois a empresa recuperou tudo antes das 8 horas do MTD/MTPD. Porém, os objetivos de continuidade **não foram totalmente cumpridos**, porque o RTO de 2 horas para os serviços críticos foi ultrapassado.

O incidente deveria, portanto, gerar uma análise do que causou a demora, quais pontos falharam e quais melhorias precisam ser feitas para que uma próxima interrupção consiga recuperar os serviços críticos dentro das 2 horas previstas.
