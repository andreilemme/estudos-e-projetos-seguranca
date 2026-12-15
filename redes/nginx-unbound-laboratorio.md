# NGINX e Unbound: servidor web, logs protegidos, HTTPS e DNS próprio

> Estudo de caso em grupo (Grupo 3) da disciplina de Administração de
> Sistemas Operacionais de Redes da FATEC Americana (2025), em três
> partes: configuração inicial do servidor NGINX, diretório de logs
> protegido por senha com analisador GoAccess, e HTTPS com Let's
> Encrypt somado à instalação do servidor DNS recursivo Unbound.
> Endereços IP e o nome de host do laboratório foram redigidos nas
> capturas.
>
> Leitura para SOC: este laboratório junta três superfícies que um
> analista monitora todo dia. O log de acesso do servidor web, aqui
> analisado pelo GoAccess, é onde aparecem varreduras, tentativas de
> força bruta e acessos a caminhos sensíveis. O HTTPS com certificado
> válido é o que separa serviço legítimo de página clonada. E o DNS
> recursivo próprio, com consultas registradas, é uma das melhores
> fontes para detectar resolução de domínios maliciosos e comunicação
> de comando e controle dentro da rede.

---

## Parte 1: configuração inicial do NGINX

A configuração do servidor NGINX foi realizada com o objetivo de
organizar o ambiente e preparar a estrutura para hospedagem do site.

![Arquivo principal de configuração do NGINX do grupo](imagens/nginx-conf-global.png)

No diretório /usr/local/etc/nginx/sites-available foi criado o arquivo
www, com o bloco server do site do grupo em IPv4 e IPv6.

![Bloco server do site, com endereços e nome de host redigidos](imagens/nginx-site-www.png)

Antes de iniciar o NGINX, a configuração foi conferida com o comando
`nginx -t`. A saída esperada é a confirmação de sintaxe correta e teste
bem-sucedido:

```text
nginx: the configuration file /usr/local/etc/nginx/nginx.conf syntax is ok
nginx: configuration file /usr/local/etc/nginx/nginx.conf test is successful
```

![Saída do nginx -t confirmando a configuração](imagens/nginx-teste-configuracao.png)

Após verificar que o arquivo de configuração está ok, o NGINX foi
iniciado com o comando `service nginx start`, e a página inicial do
servidor respondeu no navegador.

![Página inicial do NGINX respondendo no navegador](imagens/nginx-pagina-inicial.png)

## Parte 2: diretório de logs protegido e analisador GoAccess

O objetivo desta etapa é mostrar o passo a passo de adicionar
diretórios ao NGINX, protegê-los com senha e instalar um analisador de
arquivo de log.

O arquivo de configuração em /usr/local/etc/nginx/sites-available/www
foi editado para definir as regras de acesso e os diretórios que serão
disponibilizados pelo servidor. É aqui que o comportamento do site é
personalizado, garantindo que os novos recursos sejam corretamente
integrados.

![Edição do arquivo de configuração do site](imagens/nginx-location-logs.png)

O bloco location /logs é adicionado para criar um endpoint específico
onde os relatórios de acesso serão disponibilizados. Essa configuração
permite que os usuários acessem os arquivos de análise diretamente pelo
navegador, tornando a visualização dos dados mais prática e acessível.

![Bloco location /logs no editor, com endereços redigidos](imagens/nginx-location-logs-editor.png)

A linha adicionada ao Crontab automatiza a execução do GoAccess a cada
5 minutos. Isso garante que os relatórios de acesso sejam atualizados
constantemente, sem necessidade de intervenção manual. O comando gera
um arquivo HTML em /var/www/logs/index.html, permitindo uma análise
visual dos acessos ao servidor em tempo real.

![Crontab com a execução automática do GoAccess a cada 5 minutos](imagens/goaccess-crontab.png)

Nesta etapa, o usuário acessa a área protegida do site utilizando suas
credenciais. Essa autenticação garante que apenas pessoas autorizadas
possam visualizar os relatórios de acesso, reforçando a segurança do
ambiente e evitando exposição indevida de informações sensíveis.

![Autenticação para acessar a área de logs protegida](imagens/logs-autenticacao.png)

Após a autenticação bem-sucedida, o sistema apresenta a interface com
os relatórios gerados pelo GoAccess. Aqui é possível visualizar
métricas detalhadas sobre os acessos ao servidor, como páginas mais
visitadas, origem dos usuários e estatísticas em tempo real, tornando a
análise prática e intuitiva.

![Dashboard do GoAccess com as métricas de acesso ao servidor](imagens/goaccess-dashboard.jpg)

### Conclusão da parte 2

A atividade foi concluída com sucesso, atendendo a todos os requisitos
propostos. Foram configurados os diretórios no NGINX, implementada a
proteção por senha e instalado o analisador de logs GoAccess com
atualização automática via Crontab. Com isso, o servidor está preparado
para oferecer relatórios de acesso em tempo real, garantindo maior
controle e visibilidade sobre as operações. Essa prática reforça a
importância da automação e da segurança na administração de servidores
web, tornando o ambiente mais eficiente e confiável.

## Parte 3: HTTPS com Let's Encrypt e servidor DNS Unbound

A primeira etapa foi instalar e configurar o NGINX para emitir os
certificados utilizando o Let's Encrypt, com redirecionamento para
HTTPS e os caminhos dos certificados no bloco server.

![Configuração HTTPS do NGINX com certificados Let's Encrypt, endereços redigidos](imagens/nginx-https-letsencrypt.png)

A conferência pelo SSL Labs foi tentada, mas o site do grupo não estava acessível publicamente no momento do teste, como mostra a captura. Fica registrado como limitação do laboratório: certificado emitido não é o mesmo que serviço validado de fora.

![Resultado da análise do SSL Labs para o site do grupo, endereços redigidos](imagens/ssl-labs-resultado.png)

### Instalando e configurando o Unbound

O arquivo de configuração original do Unbound foi movido para
unbound.conf.orig:

```bash
cd /usr/local/etc/unbound
mv unbound.conf unbound.conf.orig
touch unbound.conf
chown -R unbound:unbound /usr/local/etc/unbound/var
```

Depois, o arquivo /usr/local/etc/unbound/unbound.conf foi editado com o
conteúdo da captura, incluindo registro de consultas e respostas.

![Arquivo de configuração do Unbound](imagens/unbound-conf.png)

Após a edição do arquivo, o Unbound foi iniciado e o comando dig foi
testado antes e depois, onde se pode ver a diferença do servidor DNS
que responde à consulta.

![Consulta dig antes da subida do Unbound](imagens/dig-antes-unbound.png)

![Consulta dig depois, respondida pelo Unbound local](imagens/dig-depois-unbound.png)
