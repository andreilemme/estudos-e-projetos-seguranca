# Plano de Resposta a Incidentes: empresa de e-commerce (estudo de caso)

> Trabalho acadêmico da FATEC Americana sobre resposta a incidentes,
> aplicado a uma empresa de e-commerce fictícia. Nenhum dado real é usado.
>
> Leitura para SOC: o plano cobre classificação de incidentes, estrutura
> de CSIRT, procedimentos de resposta, comunicação e melhoria contínua,
> que é o fluxo que um analista de SOC executa no dia a dia.

---

### Atividade 1 – Identificação e classificação de possíveis incidentes

**1. Ataque de ransomware**

a) **Descrição e causas:** O ransomware é um ataque que bloqueia ou criptografa os arquivos e sistemas da empresa, geralmente exigindo pagamento para liberar o acesso. Pode ocorrer por e-mails falsos, links maliciosos ou falhas de segurança.

b) **Sistemas afetados:** Servidores, banco de dados, plataforma de vendas e sistema de gestão de pedidos.

c) **Impactos:** Interrupção das vendas, prejuízos financeiros, atraso nas entregas, possíveis problemas legais e perda de confiança dos clientes.

d) **Gravidade:** Crítica, pois pode paralisar a operação da empresa e comprometer informações importantes.

**2. Vazamento de dados de clientes**

a) **Descrição e causas:** Ocorre quando informações pessoais dos clientes são acessadas ou divulgadas sem autorização. Pode acontecer por falhas nos sistemas, senhas fracas ou ataques de hackers.

b) **Sistemas afetados:** Banco de dados de clientes, histórico de compras e sistemas de cadastro.

c) **Impactos:** Exposição de dados pessoais, possíveis fraudes, prejuízos à imagem da empresa e consequências legais relacionadas à LGPD.

d) **Gravidade:** Crítica, considerando o risco de exposição de informações pessoais de muitos clientes.

**3. Ataque de negação de serviço (DDoS)**

a) **Descrição e causas:** Ocorre quando diversos acessos maliciosos sobrecarregam o site, fazendo com que ele fique lento ou indisponível.

b) **Sistemas afetados:** Plataforma de vendas, servidores e serviços utilizados pelos clientes.

c) **Impactos:** Perda de vendas, dificuldade de acesso ao site, reclamações dos clientes e prejuízos financeiros.

d) **Gravidade:** Alta, pois afeta diretamente a disponibilidade do e-commerce. Pode se tornar crítica caso a interrupção seja prolongada.

### Atividade 2 – Estruturação do CSIRT

**a) Composição da equipe**

Como a empresa é de médio porte, o CSIRT pode ser formado por profissionais da própria equipe de TI, com apoio de outras áreas quando necessário.

A equipe será composta por:
- Coordenador do CSIRT;
- Analista de Segurança da Informação;
- Analista de Infraestrutura e Redes;
- Analista de Sistemas e Banco de Dados;
- Representantes do Jurídico, Compliance e Comunicação, quando necessário.

**b) Funções e responsabilidades**

O analista de segurança será responsável por identificar ameaças, analisar alertas e investigar os incidentes.

O profissional de infraestrutura cuidará dos servidores, redes e medidas de contenção.

O analista de sistemas e banco de dados ficará responsável por verificar os sistemas afetados e auxiliar na recuperação das informações.

As áreas jurídica, de compliance e comunicação apoiarão nas questões legais e na comunicação com clientes e outras partes envolvidas.

**c) Responsabilidades do coordenador**

O coordenador deverá organizar a equipe, definir prioridades, acompanhar as ações realizadas e manter a gestão informada sobre os incidentes mais graves.

**d) Critérios para acionamento e escalonamento**

O CSIRT deverá ser acionado sempre que houver suspeita de invasão, vazamento de dados, indisponibilidade anormal dos sistemas ou qualquer ameaça à segurança.

Incidentes de baixa gravidade poderão ser tratados pela equipe técnica. Já os incidentes de alta gravidade ou críticos deverão ser comunicados imediatamente ao coordenador e à alta gestão.

### Atividade 3 – Desenvolvimento dos procedimentos de resposta

**Incidente escolhido: Ataque de ransomware**

**a) Preparação**

A empresa deverá manter backups atualizados e protegidos, antivírus, ferramentas de monitoramento e controles de acesso. Também deverá treinar os funcionários para reconhecer e-mails suspeitos.

Responsáveis: Equipe de TI e Segurança da Informação.

Justificativa: Essas medidas ajudam a prevenir ataques e permitem recuperar os sistemas com mais segurança.

**b) Detecção e análise**

O incidente poderá ser identificado por alertas de segurança, arquivos criptografados, mensagens de resgate ou comportamento anormal dos servidores.

A equipe deverá analisar os registros dos sistemas, identificar os equipamentos afetados e preservar as evidências. A gravidade será definida conforme o impacto nas operações e nos dados.

Responsáveis: Analista de Segurança e Analista de Infraestrutura.

Justificativa: Identificar rapidamente o ataque permite tomar decisões e evitar danos maiores.

**c) Contenção**

Os equipamentos infectados deverão ser isolados da rede para impedir que o ataque se espalhe. Também poderá ser necessário bloquear acessos suspeitos e suspender temporariamente alguns serviços.

Responsáveis: Equipe de Segurança e Infraestrutura.

Justificativa: O isolamento reduz o risco de outros sistemas serem comprometidos.

**d) Erradicação**

A equipe deverá remover os arquivos maliciosos, corrigir as vulnerabilidades exploradas, atualizar os sistemas e redefinir as senhas que possam ter sido comprometidas.

Responsáveis: Equipe de Segurança e TI.

Justificativa: Essas ações são necessárias para eliminar a ameaça e diminuir a possibilidade de um novo ataque.

**e) Recuperação**

Após confirmar que a ameaça foi eliminada, a empresa deverá restaurar os sistemas utilizando backups seguros. Antes de liberar os serviços, será necessário realizar testes para verificar se tudo está funcionando corretamente.

Responsáveis: Equipe de Infraestrutura, Sistemas e Banco de Dados.

Justificativa: A recuperação deve garantir que a empresa volte a operar sem colocar os dados e sistemas em risco.

**f) Pós-incidente**

Depois de resolver o problema, a equipe deverá elaborar um relatório explicando o que aconteceu, quais medidas foram adotadas e quais melhorias são necessárias.

Responsáveis: Coordenador do CSIRT e equipe técnica.

Justificativa: A análise do ocorrido permite corrigir falhas e melhorar a preparação da empresa para futuros incidentes.

### Atividade 4 – Comunicação e escalonamento

**a) Comunicação ao CSIRT**

Qualquer funcionário que identificar uma atividade suspeita deverá informar imediatamente a equipe de TI por meio de um canal interno definido, como e-mail corporativo ou sistema de chamados.

**b) Acionamento da alta gestão**

A alta gestão deverá ser comunicada quando o incidente provocar interrupção significativa das vendas, vazamento de informações, grandes prejuízos financeiros ou riscos legais.

**c) Participação das áreas internas**

A equipe de TI será responsável pelas ações técnicas. O Jurídico e Compliance avaliarão as obrigações legais, enquanto a equipe de Comunicação ficará responsável por transmitir informações claras aos envolvidos.

**d) Comunicação externa**

Caso o incidente envolva dados pessoais e apresente risco ou dano relevante aos titulares, a empresa deverá avaliar e realizar as comunicações exigidas pela LGPD, incluindo a ANPD e os clientes afetados, quando aplicável.

Fornecedores também deverão ser comunicados quando seus serviços ou integrações forem afetados.

**e) Registro das comunicações**

Todas as comunicações deverão ser registradas, incluindo data, horário, responsável, destinatário e informações transmitidas.

Esses registros serão importantes para acompanhar o incidente e comprovar as providências adotadas.

### Atividade 5 – Monitoramento e melhoria contínua

**a) Indicadores de desempenho (KPIs)**

A empresa poderá utilizar os seguintes indicadores:
- **Tempo médio de detecção:** Mede quanto tempo a equipe leva para identificar um incidente.
- **Tempo médio de contenção:** Avalia quanto tempo é necessário para controlar a ameaça e impedir sua propagação.
- **Tempo médio de recuperação:** Mede o tempo necessário para restaurar os sistemas e voltar à operação normal.
- **Quantidade de incidentes recorrentes:** Ajuda a identificar problemas de segurança que continuam acontecendo.

**b) Registro e documentação**

Todos os incidentes deverão ser registrados em um sistema de chamados ou relatórios internos, contendo data, descrição do problema, sistemas afetados, responsáveis, ações realizadas e resultados obtidos.

**c) Treinamento e simulação**

A empresa deverá realizar treinamentos periódicos com os funcionários sobre golpes virtuais, senhas seguras e identificação de ameaças.

Também poderão ser feitas simulações de ataques, como ransomware e vazamento de dados, para testar a capacidade de resposta da equipe.

**d) Revisão e atualização do plano**

O PRI deverá ser revisado pelo menos uma vez por ano e sempre que ocorrer um incidente grave, uma mudança importante nos sistemas ou a identificação de novas ameaças.

As melhorias deverão considerar os resultados dos indicadores, os testes realizados e as dificuldades encontradas pela equipe.

### Conclusão

A criação de um Plano de Resposta a Incidentes é importante para que a empresa esteja preparada para possíveis ataques e problemas de segurança.

Com uma equipe organizada, procedimentos definidos e treinamentos constantes, será possível reduzir os prejuízos, proteger os dados dos clientes e garantir maior segurança e continuidade das operações do e-commerce.
