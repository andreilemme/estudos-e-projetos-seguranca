# Laboratório de criptografia: RSA, GnuPG, hashes, assinatura e certificados

> Trabalho prático em dupla da disciplina de Criptografia da FATEC
> Americana (2025), de Andrei Leme de Alvarenga e Fabio Junio da Silva
> Mendes. O laboratório cobre a demonstração matemática do RSA em
> Python, instâncias dual-stack no AWS Learner Lab, geração de chaves
> GnuPG com publicação em servidor SKS, troca de arquivo cifrado, hashes
> e efeito avalanche, assinatura digital, comparação Telnet vs. SSH no
> Wireshark e certificados SSL válidos e problemáticos. Endereços IP
> públicos das instâncias e e-mails institucionais foram redigidos nas
> capturas.
>
> Leitura para SOC: criptografia aplicada aparece no dia a dia da
> detecção como tráfego cifrado que não pode ser inspecionado, hash
> como verificação de integridade de evidência e de arquivo suspeito,
> assinatura como prova de autoria e certificado inválido ou expirado
> como sinal de interceptação ou de serviço mal configurado. O
> contraste Telnet vs. SSH mostra, em captura real, por que protocolo
> em texto claro vaza credencial para qualquer um no caminho.

---

## 1. RSA: geração das chaves e cifragem dos sobrenomes

Demonstração matemática dos cálculos para a determinação das chaves
pública e privada de um criptossistema assimétrico a partir da escolha
dos valores de p e q. O código completo está em
[codigo-rsa-didatico.py](codigo-rsa-didatico.py).

![Código RSA em Python, parte 1: inverso multiplicativo, exponenciação modular e geração das chaves](imagens/rsa-codigo-parte-1.png)

![Código RSA em Python, parte 2: cifragem e decifragem dos sobrenomes](imagens/rsa-codigo-parte-2.png)

![Execução do código: chaves geradas e sobrenomes cifrados e decifrados](imagens/rsa-execucao.png)

Resumo: o código em Python demonstra o funcionamento do algoritmo RSA,
gerando chaves pública e privada a partir de dois números primos. Em
seguida, ele converte os sobrenomes "ALVARENGA" e "MENDES" em números,
cifra com a chave pública e decifra com a privada. As funções realizam
o cálculo modular e a exponenciação para garantir segurança. Por fim, o
resultado mostra a mensagem cifrada e recuperada corretamente,
comprovando o processo de criptografia e descriptografia.

### Importância de destruir os valores p e q após a geração

Os valores p e q são os números primos usados na geração das chaves do
algoritmo RSA. A segurança desse sistema depende do fato de que é muito
difícil fatorar o número n = p × q para descobrir seus primos originais.

Se alguém conseguir obter p e q, poderá calcular φ(n) = (p − 1)(q − 1)
e, a partir disso, encontrar o valor de d, que é o expoente da chave
privada. Com o valor de d, o invasor conseguiria decifrar qualquer
mensagem enviada ou até assinar dados falsos em nome do dono da chave.

Por isso, após gerar as chaves pública e privada, é fundamental apagar
e destruir os valores de p e q para evitar que qualquer pessoa possa
reconstruir a chave privada e comprometer a segurança do sistema.

## 2. Instâncias no AWS Learner Lab em modo dual-stack

A instância foi criada corretamente no AWS Learner Lab, utilizando a
VPC padrão do ambiente. Durante o processo, foi habilitado o suporte a
IPv6 conforme orientado em aula e configurado o bloco IPv6 na VPC e na
sub-rede. Como resultado, a instância recebeu endereços IPv4 público e
IPv6 global (redigidos na captura).

![Console AWS mostrando os endereços IPv4 e IPv6 da instância, redigidos](imagens/aws-instancia-dual-stack.png)

A presença simultânea de IPv4 e IPv6 comprova que a rede foi
configurada corretamente para operar em modo dual-stack. Esse endereço
IPv6 só é atribuído quando:

- o bloco IPv6 foi criado na VPC;
- a sub-rede foi associada ao bloco IPv6;
- as rotas IPv6 foram configuradas corretamente via Internet Gateway;
- as regras de Security Group permitem ICMPv6.

Com isso, a instância está pronta para a execução dos testes de
conectividade solicitados na atividade, como ping, ping6, traceroute e
traceroute6, tanto para IPv4 quanto para IPv6.

A mesma comprovação foi feita na instância do Fabio, também em modo
dual-stack: a configuração só é concluída corretamente quando a VPC, a
sub-rede, as rotas e o Security Group estão ajustados para suportar
tráfego IPv6, deixando a instância pronta para os testes de
conectividade em ambos os protocolos.

![Instância do Fabio em execução no console AWS, com o ID redigido](imagens/aws-instancia-fabio.png)

## 3. Geração das chaves GnuPG e publicação no servidor SKS

Geração do par de chaves de cada integrante com o GnuPG e publicação da
chave pública no servidor de chaves SKS, com busca de confirmação pelo
nome.

![Geração da chave GnuPG do Andrei e listagem das chaves](imagens/gnupg-geracao-chave-andrei.png)

![Busca da chave pública do Andrei no servidor SKS](imagens/sks-busca-andrei.png)

![Geração da chave GnuPG do Fabio e exportação da chave pública](imagens/gnupg-geracao-chave-fabio.png)

![Busca da chave pública do Fabio no servidor SKS](imagens/sks-busca-fabio.png)

Após a configuração do GnuPG e do servidor SKS, foram obtidos os
resultados demonstrados nas imagens.

## 4. Troca de arquivo cifrado entre a dupla

Cada integrante criptografou um arquivo de texto com a chave pública do
outro e enviou para a descriptografia com a chave privada
correspondente. O arquivo cifrado resultante, no formato OpenPGP, foi a
evidência da entrega.

![Criptografando o arquivo para o Fabio com a chave pública dele](imagens/gpg-criptografar-para-fabio.png)

![Kleopatra confirmando a descriptografia do arquivo recebido pelo Fabio](imagens/kleopatra-descriptografia-fabio.png)

![Criptografando o arquivo para o Andrei com a chave pública dele](imagens/gpg-criptografar-para-andrei.png)

![Kleopatra confirmando a descriptografia do arquivo recebido pelo Andrei](imagens/kleopatra-descriptografia-andrei.png)

## 5. Funções de hash: MD5, SHA-1 e SHA-256 e o efeito avalanche

Para realizar este exercício, primeiro criei um arquivo de texto
chamado teste.txt com um conteúdo simples. Depois, gerei os valores de
hash usando os algoritmos MD5, SHA-1 e SHA-256. Os comandos utilizados
foram:

```bash
md5sum teste.txt
sha1sum teste.txt
sha256sum teste.txt
```

![Hashes MD5, SHA-1 e SHA-256 do arquivo teste.txt](imagens/hashes-md5-sha1-sha256.png)

Em seguida, alterei o conteúdo do arquivo adicionando uma nova frase.
Depois da modificação, executei novamente os mesmos comandos de hash.

Ao comparar os resultados antes e depois da alteração, pude observar
que todos os hashes mudaram completamente, mesmo a alteração feita no
arquivo sendo muito pequena.

Isso acontece porque funções de hash criptográficas têm o chamado
efeito avalanche, onde qualquer pequena mudança no arquivo gera um hash
totalmente diferente. Isso é importante na segurança da informação
porque permite verificar se um arquivo foi alterado. Caso o hash seja
diferente, significa que o arquivo não é mais o mesmo, garantindo
assim a integridade dos dados.

## 6. Assinatura digital

Validação da assinatura digital em documento.txt.asc. A ferramenta GPG
confirma a autoria por meio da mensagem "Good signature", demonstrando
que o arquivo não sofreu modificações e que a chave pública corresponde
à chave privada utilizada na assinatura.

![Verificação da assinatura digital com o GPG](imagens/gpg-assinatura-verificada.png)

## 7. Telnet vs. SSH no Wireshark

Comparação, através do Wireshark, entre um serviço sem criptografia e
um serviço criptografado, demonstrando na captura dos pacotes os dados
expostos em um caso e protegidos no outro. Para o serviço sem
criptografia foi utilizado o Telnet na porta 23, com o serviço
instalado via `apt install telnetd` e a porta exposta no Security
Group. Para o serviço com criptografia, o SSH já instalado na porta 22.

![Regra do Security Group liberando a porta 23 do Telnet para o teste](imagens/security-group-telnet.png)

![Login na instância após a conexão Telnet](imagens/instancia-login-telnet.png)

![Captura Wireshark do tráfego Telnet, com os endereços redigidos](imagens/wireshark-telnet.png)

![Fluxo TCP do Telnet no Wireshark, pacotes de 1 byte em texto claro](imagens/wireshark-telnet-fluxo.png)

Fizemos o mesmo procedimento através do SSH:

![Fluxo TCP do SSH no Wireshark, conteúdo cifrado e ilegível na captura](imagens/wireshark-ssh.png)

## 8. Certificados digitais válidos e com problemas

Comparação entre websites com certificado digital com problemas e
alertas e websites com certificado digital válido, capturando a tela de
ambos e as diferenças dos campos encontrados e o que gerou o alerta no
navegador.

![Alerta do navegador para certificado expirado](imagens/certificado-expirado-alerta.png)

![Visualizador de certificados de um host com nome divergente](imagens/certificado-wrong-host.png)

![Detalhe do certificado com nome divergente do site acessado](imagens/certificado-wrong-host-detalhe.png)

![Detalhe do certificado expirado, com o período de validade vencido](imagens/certificado-expirado-detalhe.png)

![Certificado válido do Google, emitido por autoridade confiável](imagens/certificado-valido-google.png)

![Certificado válido da Microsoft](imagens/certificado-valido-microsoft.png)

![Certificado válido da Amazon, emitido pela DigiCert](imagens/certificado-valido-amazon.png)

| Critério | Site com erro SSL | Site com SSL válido |
|---|---|---|
| Emissor do certificado | Desconhecido ou autoassinado | Autoridade confiável (DigiCert) |
| Validade | Expirado ou inválido | Dentro do prazo |
| Domínio correspondente | Não corresponde ao site | Domínio correto |
| Alerta do navegador | "Conexão não é segura" | Cadeado verde |
| HTTPS | Ausente ou com erro | Ativo e funcional |

- Sites com erro mostram alertas porque o certificado não atende aos
  critérios de segurança (expirado, autoassinado, domínio errado).
- Sites válidos têm certificados emitidos por autoridades confiáveis,
  com validade ativa e correspondência exata ao domínio.
- O navegador bloqueia ou alerta o usuário para evitar riscos de
  segurança como phishing ou interceptação de dados.
