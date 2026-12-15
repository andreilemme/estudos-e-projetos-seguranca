# VPN WireGuard: manual técnico e guia de estudo

> Material de apoio do Grupo 6 da FATEC Americana (2026) para a
> implementação de uma VPN com o protocolo WireGuard, em laboratório
> virtualizado. Trabalho em grupo, creditado ao Grupo 6. A implementação
> prática está documentada no relatório do PISRC, neste mesmo
> repositório: [PISRC: ecossistema corporativo com firewall Debian e VPN
> WireGuard](pisrc-firewall-debian.md).
>
> Leitura para SOC: acesso remoto é uma das portas de entrada mais
> visadas de uma empresa. Entender como uma VPN moderna autentica,
> cifra e atravessa o firewall é base para triar alertas de acesso
> remoto, reconhecer handshake anômalo e validar se um túnel deveria
> mesmo existir.

---

## Conceitos

- **VPN (Virtual Private Network):** tecnologia que cria um túnel
  criptografado sobre uma rede pública, permitindo acesso seguro a
  recursos internos.
- **WireGuard:** protocolo de VPN moderno, com criptografia atual
  (ChaCha20 e Poly1305), focado em alto desempenho e simplicidade.
- **Handshake:** processo inicial de negociação em que os peers trocam
  chaves e validam identidades antes de trafegar dados.
- **NAT (Network Address Translation):** técnica que permite a vários
  dispositivos de uma rede privada compartilhar um único IP público.
- **DNAT (Destination NAT):** redirecionamento de porta, usado no
  firewall para enviar tráfego vindo da internet a um servidor
  específico da rede interna.
- **CIDR:** notação de endereçamento como /24, que define o tamanho da
  sub-rede. Erros aqui impedem a comunicação entre o túnel e a rede
  física.
- **Peer:** cada ponto de conexão na VPN. No WireGuard não há hierarquia
  rígida de servidor e cliente, todos são peers.

## Arquitetura da solução

A topologia implementada tem três camadas lógicas:

1. **Cliente externo:** host que solicita acesso à rede corporativa.
2. **Firewall de borda:** gateway que gerencia a segurança e o
   redirecionamento de pacotes via DNAT.
3. **Servidor VPN interno:** ponto final do túnel, que processa a
   criptografia e concede acesso à LAN.

## Lógica de configuração

### Criptografia assimétrica e Cryptokey Routing

O WireGuard usa Cryptokey Routing. Cada nó gera um par de chaves: a
chave pública é entregue ao outro nó e a chave privada nunca sai do
próprio equipamento. Se as chaves estiverem trocadas ou incorretas, o
handshake falha silenciosamente, sem mensagem de erro clara para quem
tenta conectar. Esse comportamento é uma característica de segurança:
quem não tem a chave certa não recebe nem confirmação de que o serviço
existe.

### O papel do firewall

Como o servidor VPN está escondido na rede interna, o pacote do cliente
chega primeiro ao firewall. Três regras fazem o caminho funcionar:

- **PREROUTING (DNAT):** se chegar tráfego na porta UDP 51820, o
  firewall redireciona para o IP do servidor VPN.
- **FORWARD:** autoriza o tráfego a atravessar o firewall de uma
  interface para outra.
- **MASQUERADE:** garante que o servidor VPN saiba para onde responder,
  mascarando o IP de origem.

## Troubleshooting: lições aprendidas

1. **Isolamento de rede no hipervisor:** o modo NAT padrão do VirtualBox
   isola as VMs entre si. A mudança para Rede NAT foi vital para
   permitir visibilidade entre as máquinas.
2. **Handshake sem retorno:** o sintoma "0 B received" no cliente indica
   que o pacote saiu, mas não voltou. A causa era a falta da regra de
   encaminhamento ativa no kernel do firewall.
3. **Sincronização de chaves:** o menor erro na cópia das chaves públicas
   impede o estabelecimento do túnel, e a falha é silenciosa.

## Leitura defensiva

- **Falha silenciosa é recurso, não defeito:** para o defensor, um
  serviço de acesso remoto que não responde a quem não tem a chave certa
  reduz reconhecimento e enumeração por atacantes.
- **Só uma porta exposta:** o DNAT publica exatamente um serviço, em UDP,
  para um host interno específico. Todo o resto da rede continua
  invisível de fora.
- **Sintoma clássico vira regra de triagem:** cliente enviando e não
  recebendo nada aponta para bloqueio de retorno no firewall. Saber ler
  esse sintoma encurta o tempo de diagnóstico em incidente de acesso
  remoto.
- **Chave pública registrada é identidade:** cada peer autorizado tem
  nome, chave e endereço virtual conhecidos. Acesso fora desse inventário
  é evento para investigar.
