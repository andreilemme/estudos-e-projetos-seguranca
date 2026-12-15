# WannaCry (2017): estudo de caso

> Estudo acadêmico da FATEC Americana sobre o incidente WannaCry, a partir de
> fontes públicas (Microsoft, Europol e National Audit Office).
>
> Leitura para SOC: o caso é a referência clássica de como patch atrasado,
> protocolo legado e rede plana transformam uma falha conhecida em crise.
> Gestão de vulnerabilidades e segmentação são controles de detecção e
> contenção, não só de prevenção.

---

## O incidente

O ataque do **WannaCry ocorreu em maio de 2017**, tendo seu principal surto
começado em **12 de maio de 2017**. Ele se espalhou rapidamente por vários
países e chamou muita atenção por atingir empresas, hospitais, órgãos
públicos e usuários comuns.

O WannaCry foi um **ransomware** com comportamento de **worm**: depois de
infectar um computador, criptografava arquivos e exigia pagamento de resgate,
e ao mesmo tempo procurava outros computadores vulneráveis na rede para
continuar se espalhando sem depender da interação do usuário. Essa
propagação automática foi uma das principais razões para o ataque ter
alcançado uma escala tão grande, tornando-se um dos casos mais conhecidos da
história recente de segurança da informação.

## Vetor: SMBv1 e EternalBlue

O principal alvo eram **sistemas Microsoft Windows** que utilizavam o
protocolo **SMBv1 (Server Message Block 1.0)**, em versões como Windows 7 e
Windows Server 2008, antigas ou sem as atualizações de segurança necessárias.

A vulnerabilidade explorada estava no SMBv1, principalmente a
**CVE-2017-0144**, dentro do conjunto corrigido pela atualização
**MS17-010**. A falha permitia enviar mensagens especialmente preparadas para
um servidor SMBv1 e **executar código remotamente** no computador afetado,
sem precisar de autenticação em muitas situações. A exploração ficou
conhecida como **EternalBlue**.

Um detalhe importante: a Microsoft já tinha disponibilizado o patch
MS17-010 em **14 de março de 2017**, quase dois meses antes do ataque. Mesmo
assim, muitos computadores continuavam sem a atualização.

## Impacto

Arquivos foram criptografados, sistemas ficaram indisponíveis e várias
organizações interromperam ou reduziram suas atividades. Diversos setores
foram afetados: saúde, transporte, indústria, empresas privadas, órgãos
públicos e usuários domésticos.

Um dos casos mais conhecidos foi o **NHS, sistema público de saúde do Reino
Unido**. Segundo o National Audit Office, milhares de consultas e
procedimentos foram cancelados, com estimativa de aproximadamente **19 mil
consultas canceladas**. A Microsoft informou que o WannaCrypt havia atingido
centenas de milhares de máquinas em mais de 150 países, e o Europol
classificou o incidente como um ataque de escala sem precedentes naquele
momento. Além dos prejuízos financeiros, houve problemas de disponibilidade
e interrupção de serviços importantes.

## Poderia ter sido evitado?

Em grande parte, sim. A principal medida teria sido **instalar a atualização
MS17-010** antes do ataque. Outra seria **desabilitar o SMBv1** quando não
fosse necessário, como a própria Microsoft recomendava. Também ajudariam
manter sistemas atualizados, controlar o tráfego de rede, fazer backups e
evitar manter sistemas antigos e sem suporte conectados à rede.

O caso mostra que uma vulnerabilidade conhecida ainda pode causar um grande
problema quando a organização demora para corrigir seus sistemas.

## Controles que reduzem esse risco hoje

- **Gerenciamento de atualizações e correções**, com patches aplicados
  rapidamente em sistemas operacionais e softwares;
- desativação de protocolos antigos e desnecessários, como o SMBv1;
- firewall e controle das portas de rede;
- segmentação da rede, dificultando a movimentação do malware;
- antivírus e soluções de EDR para detectar comportamentos suspeitos;
- backups frequentes e, principalmente, cópias protegidas contra alteração;
- controle de privilégios dos usuários;
- monitoramento de eventos e alertas de segurança.

A própria Microsoft destacou que sistemas atualizados e tecnologias modernas
de proteção apresentavam uma resistência maior ao ataque.

## Lição aprendida

Para mim, a principal lição foi que **não basta existir uma correção de
segurança; é necessário aplicá-la corretamente e dentro de um prazo
adequado**. O WannaCry explorou uma vulnerabilidade já corrigida, e mesmo
assim muitos computadores continuavam vulneráveis.

O incidente também mostrou a importância de não depender de uma única camada
de proteção: mesmo que uma falha passe por algum mecanismo, segmentação,
EDR, firewall, backups e controle de privilégios podem limitar o impacto.
Outra lição importante foi o risco de manter **sistemas antigos e protocolos
desatualizados** em funcionamento por muito tempo.

## Conclusão

Depois de estudar o WannaCry, considero que o maior desafio para manter um
sistema operacional seguro atualmente é **acompanhar a evolução das ameaças
e manter os sistemas realmente atualizados e bem configurados**. Muitas
vezes a vulnerabilidade já é conhecida e tem correção disponível, mas o
problema continua porque a atualização não foi instalada, porque existe um
sistema antigo que não pode ser atualizado ou porque configurações continuam
abertas sem necessidade.

Segurança também não depende apenas do antivírus ou do sistema operacional:
é necessário ter várias camadas de proteção, monitoramento e uma equipe que
consiga perceber rapidamente quando alguma coisa está fora do normal. O
WannaCry mostrou isso de forma clara: uma vulnerabilidade em um protocolo
antigo, combinada com sistemas sem atualização, foi suficiente para
transformar um ataque em problema de escala mundial. Manter os sistemas
atualizados, reduzir a superfície de ataque e estar preparado para responder
a incidentes são partes fundamentais da segurança atualmente.

## Fontes consultadas

- **Microsoft, Security Bulletin MS17-010:** informações sobre a
  vulnerabilidade do SMBv1 e a atualização de segurança lançada em março de
  2017.
- **Microsoft, WannaCrypt ransomware worm targets out-of-date systems:**
  informações sobre o funcionamento e a propagação do WannaCry.
- **Europol, WannaCry Ransomware:** informações sobre o ataque, propagação e
  impacto internacional.
- **National Audit Office, Investigation: WannaCry cyber attack and the
  NHS:** informações sobre os impactos do ataque no sistema de saúde do
  Reino Unido.
