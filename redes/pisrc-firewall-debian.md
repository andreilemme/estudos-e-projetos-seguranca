# PISRC: ecossistema corporativo com firewall Debian e VPN WireGuard

> Relatório de laboratório da FATEC Americana (2026), da disciplina de
> Planejamento e Implementação de Serviços de Rede de Computadores
> (PISRC). Ambiente virtualizado, com máquinas Debian simulando a
> infraestrutura de uma empresa: firewall de borda, servidor de VPN
> interno e cliente remoto. Todos os endereços são de laboratório.
>
> Leitura para SOC: este projeto mostra, na prática, os controles que um
> analista monitora todos os dias. Segmentação entre WAN e LAN, NAT,
> redirecionamento de porta controlado, túnel criptografado com
> autenticação por chave e persistência de regras. Entender como isso é
> construído é o que permite reconhecer, num log, a diferença entre
> tráfego legítimo de VPN e tentativa de acesso indevido.

---

## Arquitetura

A implementação começou pelo nó de firewall, em Debian 13, com duas
interfaces de rede para isolar o tráfego externo (WAN) da rede interna
(LAN). A interface interna, `enp0s8`, recebeu o endereço estático
192.168.0.1 e passou a ser o gateway padrão dos demais servidores da
infraestrutura.

Para a rede interna 192.168.0.0/24 conseguir sair para a internet, foram
habilitados o encaminhamento de pacotes (`ip_forward`) e a regra de
MASQUERADE no iptables. Isso era necessário, por exemplo, para
atualização de repositórios e para a comunicação SMTP do servidor de
e-mail do ecossistema.

O servidor de VPN foi criado por clonagem da máquina base, técnica usada
para modularizar os serviços e acelerar o deploy. Depois da clonagem, os
endereços MAC das interfaces foram regenerados para evitar conflito de
camada 2, o endereçamento estático foi reconfigurado para 192.168.0.10 e
o hostname definido como `vpnserver`, com `hostnamectl` e ajuste do
`/etc/hosts`, para identificação correta dos nós nos logs de auditoria.

## VPN WireGuard

A VPN usa o protocolo WireGuard, fundamentado em criptografia
assimétrica. Cada nó gera um par de chaves Curve25519: a chave privada
permanece em sigilo no próprio servidor e a chave pública é usada para
autenticar o cliente remoto, um Debian 11.

Na interface virtual `wg0` do servidor, a rede do túnel foi definida
como 10.0.0.1/24, com escuta na porta UDP 51820. As regras de `PostUp`
garantem o NAT do tráfego vindo da VPN pela interface física. O cliente
recebeu o endereço virtual 10.0.0.2/24, e o servidor registrou
previamente a chave pública do cliente associada a esse endereço, com
`wg set`. Esse registro é o que permite ao WireGuard identificar e
descriptografar apenas pacotes de dispositivos autorizados.

Como o servidor de VPN fica escondido na rede interna, o acesso externo
passa por uma regra de DNAT no firewall de borda: todo o tráfego UDP
destinado à porta 51820 é redirecionado para o servidor interno.

```bash
iptables -t nat -A PREROUTING -i enp0s3 -p udp --dport 51820 -j DNAT --to-destination 192.168.0.10
```

## Problemas enfrentados e correções

O projeto rendeu uma sequência real de troubleshooting, registrada no
relatório:

- **Conflito de endereçamento no cliente:** erro de parsing de
  configuração e colisão de IP, corrigidos com o ajuste da sintaxe de
  `AllowedIPs` e a reconfiguração do cliente para 10.0.0.2/24, eliminando
  a colisão com o servidor em 10.0.0.1.
- **Handshake sem resposta:** o cliente registrava dados enviados e
  0 B recebidos, sintoma clássico de pacote que sai e não volta. As
  causas foram uma falha de kernel no nó `vpnserver` (soft lockup) e o
  isolamento causado pelo modo NAT padrão do hipervisor. A correção foi
  migrar as interfaces WAN para o modo NAT Network e aumentar CPU e RAM
  das máquinas virtuais.
- **Volatilidade das regras:** após reiniciar as VMs na migração de
  topologia, as regras de iptables se perderam e precisaram ser
  reinstanciadas. A solução definitiva foi o pacote
  `iptables-persistent`, que carrega as tabelas de NAT e FILTER no boot
  pelo serviço `netfilter-persistent`.
- **Falha de adjacência de camada 2:** teste de ICMP com 100% de perda
  entre cliente e gateway, por isolamento de broadcast no hipervisor.
  Sem adjacência, nenhum datagrama de negociação do WireGuard tem rota
  válida.
- **Lease de DHCP persistente:** o cliente manteve endereçamento da
  sub-rede interna por lease expirado. A correção foi configurar
  endereço estático na faixa do gateway, eliminando a dependência de
  DHCP.
- **Interoperabilidade iptables e nftables:** regras aplicadas via
  iptables não eram processadas como esperado no Debian 13, com descarte
  na chain PREROUTING. Foi aplicada uma política de FORWARD permissiva
  temporária e mascaramento na interface interna para viabilizar os
  testes.
- **Descompasso de chaves:** divergência entre as chaves públicas
  configuradas nos arquivos `.conf` causava descarte silencioso de
  pacotes. No WireGuard, o conceito é o de Cryptokey Routing: cada peer
  precisa da chave pública exata do correspondente. A sincronização
  manual das chaves restabeleceu a confiança mútua.

## Validação

A validação final foi feita com `wg show` nos dois nós: campo
`latest handshake` presente, indicando sincronia criptográfica entre
cliente e servidor, e tráfego bidirecional de dados, com bytes recebidos
no cliente e comunicação segura com o endereço virtual 10.0.0.1 do
servidor. A interface `wg0` subiu via `wg-quick`, com MTU padrão de 1420
octetos e o peer 10.0.0.2 persistido no kernel.

## Leitura defensiva

- **Segmentação antes de tudo:** o servidor de VPN não fica exposto
  diretamente. Só a porta UDP 51820 é redirecionada, para um host
  específico. É o princípio do menor privilégio aplicado à borda.
- **Autenticação por chave, sem senha:** só estabelece túnel quem tem a
  chave privada correspondente a uma chave pública registrada. Para o
  SOC, isso significa que tentativas de handshake de origens não
  registradas são, por definição, suspeitas.
- **Persistência de regras é controle de segurança:** regra que some no
  reboot é brecha silenciosa. O `iptables-persistent` fecha esse ponto,
  e a conferência de regras ativas entra na rotina de auditoria.
- **Sintomas viram detecção:** "enviou e não recebeu nada", descarte em
  PREROUTING e handshake ausente são padrões que aparecem em log e
  merecem alerta quando fogem do comportamento esperado.
