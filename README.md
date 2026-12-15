# Estudos e Projetos de Segurança

Sou Andrei Leme de Alvarenga, estudante de Tecnologia em Segurança da
Informação na FATEC Americana, com foco em SOC e Blue Team: detecção,
resposta a incidentes, gestão de vulnerabilidades e inteligência de
ameaças.

Este repositório reúne 18 trabalhos acadêmicos e estudos que produzi durante a
graduação, organizados por tema. São cenários fictícios, estudos de caso de
incidentes públicos ou laboratório autorizado, declarados como tal em cada
arquivo. Nenhum material de empregador é publicado aqui.

## Projetos por tema

### Resposta a incidentes

| Estudo | O que mostra |
|---|---|
| [Plano de Resposta a Incidentes: e-commerce](resposta-a-incidentes/plano-resposta-incidentes-ecommerce.md) | Classificação de incidentes, estrutura de CSIRT, procedimentos de resposta, comunicação e melhoria contínua em cenário fictício |

### Forense digital

| Estudo | O que mostra |
|---|---|
| [Perícia forense: exercícios práticos](forense-digital/pericia-forense-exercicios.md) | Integridade de evidência com hash, timeline MAC times, arquivos deletados, carving, metadados EXIF e análise de logs SSH, com comandos reais de laboratório |

### Gestão de vulnerabilidades

| Estudo | O que mostra |
|---|---|
| [OWASP Risk Rating: CVE-2022-22186](gestao-de-vulnerabilidades/owasp-risk-rating-cve-2022-22186.md) | Priorização de uma CVE real com a metodologia OWASP, separando fato de hipótese e comparando com o CVSS |
| [CVSS 3.1: CVE-2022-22186](gestao-de-vulnerabilidades/cvss-31-cve-2022-22186.md) | Vetor base justificado métrica a métrica, divergência FIRST/fabricante vs. NVD e simulações temporal e ambiental da mesma CVE |
| [Escalonamento de privilégio no Windows](gestao-de-vulnerabilidades/escalonamento-privilegios-windows.md) | Três CVEs reais de escalonamento local (ks.sys, afd.sys e WER) com impacto, exploração, prevenção e fontes primárias |

### Modelagem de ameaças

| Estudo | O que mostra |
|---|---|
| [FinBank: modelagem STRIDE](modelagem-de-ameacas/finbank-stride.md) | Registro de ameaças de um banco digital fictício, com contramedidas mapeadas por ameaça |

### Redes

| Estudo | O que mostra |
|---|---|
| [Rede hospitalar multissede](redes/rede-hospitalar-multissede.md) | Projeto completo de rede hospitalar em grupo: segmentação de IoMT, VLANs, QoS, SD-WAN com IPsec, cronograma e orçamento estimado |
| [Firewalls: fundamentos](redes/firewalls-fundamentos.md) | Estudo conceitual de tipos de firewall, regras de entrada e saída, DMZ e segmentação, com casos Target e Capital One e limites do perímetro |
| [NGINX e Unbound: laboratório](redes/nginx-unbound-laboratorio.md) | Servidor web em grupo com logs protegidos e GoAccess, HTTPS com Let's Encrypt e DNS recursivo próprio com Unbound |
| [PISRC: firewall Debian e VPN WireGuard](redes/pisrc-firewall-debian.md) | Ecossistema corporativo virtualizado: firewall de borda com iptables, DNAT, segmentação WAN/LAN e túnel WireGuard validado, com troubleshooting real |
| [VPN WireGuard: manual técnico](redes/vpn-wireguard.md) | Guia do Grupo 6 sobre Cryptokey Routing, arquitetura em três camadas, regras de firewall e lições de troubleshooting |
| [Superfície de ataque físico em meios guiados](redes/meios-guiados-ataque-fisico.md) | Par trançado, coaxial e fibra óptica comparados: tapping, vazamento eletromagnético, detecção e recomendações por ambiente |

### Estudos de caso

| Estudo | O que mostra |
|---|---|
| [WannaCry (2017)](estudos-de-caso/wannacry-2017.md) | Investigação do incidente: vetor SMBv1/EternalBlue, propagação, impacto no NHS e lições para gestão de patches |
| [PCN em interrupção crítica](estudos-de-caso/pcn-continuidade.md) | Continuidade de negócio com RTO, MTD, gestão de crise e testes, em cenário fictício de telecom |
| [Falhas de concorrência e CVEs](estudos-de-caso/falhas-concorrencia-cves.md) | Race condition, sincronização, livelock e starvation ligados a CVEs reais, com a forma de prevenção de cada falha |

### Criptografia

| Estudo | O que mostra |
|---|---|
| [Laboratório RSA e GnuPG](criptografia/rsa-gnupg-laboratorio.md) | RSA demonstrado em Python, chaves GnuPG com servidor SKS, arquivo cifrado, hashes, assinatura digital, Telnet vs. SSH no Wireshark e certificados SSL |

### Segurança de aplicações

| Estudo | O que mostra |
|---|---|
| [Segurança em interpretadores](seguranca-de-aplicacoes/interpretadores.md) | Pickle, eval, prototype pollution, REPL exposto e SSTI, com consequências e mitigações como sandboxing e monitoramento |

### Laboratório de pentest

| Estudo | O que mostra |
|---|---|
| [Pentest Lab 2026](laboratorio-pentest/pentest-lab-2026.md) | Reconhecimento e enumeração em laboratório autorizado, com leitura defensiva de cada etapa para detecção em SOC |

## Outros repositórios

- [sandbox-analise-malwares](https://github.com/andreilemme/sandbox-analise-malwares):
  laboratório pessoal de análise de malwares com REMnux e FlareVM
- [threat-landscape-cti](https://github.com/andreilemme/threat-landscape-cti):
  panorama de ameaças mapeado no MITRE ATT&CK, com metodologia e IOCs de
  exemplo
- [python-primeiros-passos](https://github.com/andreilemme/python-primeiros-passos):
  códigos de estudo em Python, organizados por tema

## Sobre os trabalhos em grupo

Alguns estudos foram produzidos em grupo na FATEC e creditam os coautores no
próprio arquivo: Júlia Hijano (perícia forense, rede hospitalar, PCN e meios guiados),
Abner Gardino (rede hospitalar), Fabio Junio da Silva Mendes (laboratório
de criptografia) o Grupo 3 (NGINX e Unbound) e o Grupo 6 (VPN WireGuard).
