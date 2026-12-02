<!--
Quem preenche cada seção (S03):
- §1 Software estudado e evidências ........ #33 (C-9)
- §2 Pergunta de pesquisa e caminho ........ #27 (A-11)
- §3 Método ................................. #27 (A-11)
- §4 Classificação nas 7 categorias ........ #26 (A-10)
- §5 Resultados ............................. #29 (B-10)
- §6 Reaproveitamento dos Labs 01–04 ....... #29 (B-10)
- §7 Ameaças à validade e calendário ....... #26 (A-10)
- §8 Limitações ............................. #27 (A-11)
- §9 O que o estudo mostrou? ................ #27 (A-11)
- §10 O que isso significa para quem usa? ... #32 (C-8)
- Referências: cada issue acrescenta as que citar.
Ao preencher uma seção, troque o marcador "Pendente" pelo conteúdo.
-->

# Desempenho e acessibilidade do site do Mercado Livre: um estudo de medição externa

Lab05 — Experimento em Software Real · Laboratório de Experimentação de Software · Engenharia de Software · PUC Minas

Grupo: integrantes A, B e C · Documento final · Dezembro de 2026

**Sumário**

1. [Software estudado e evidências](#1-software-estudado-e-evidências)
2. [Pergunta de pesquisa e caminho](#2-pergunta-de-pesquisa-e-caminho)
3. [Método](#3-método)
4. [Classificação nas 7 categorias de pesquisa](#4-classificação-nas-7-categorias-de-pesquisa)
5. [Resultados](#5-resultados)
6. [Reaproveitamento dos Labs 01–04](#6-reaproveitamento-dos-labs-0104)
7. [Ameaças à validade](#7-ameaças-à-validade)
8. [Limitações](#8-limitações)
9. [O que o estudo mostrou?](#9-o-que-o-estudo-mostrou)
10. [O que isso significa para quem usa?](#10-o-que-isso-significa-para-quem-usa)
11. [Referências](#referências)

## 1. Software estudado e evidências

> _Pendente: #33 (C-9) — software, evidências de real, em operação e alto impacto (números, links e datas de acesso)._

## 2. Pergunta de pesquisa e caminho

**Pergunta de pesquisa.**

> O desempenho e a acessibilidade do site do Mercado Livre variam conforme o tipo de página, o perfil de dispositivo e o horário de acesso? E a medição sintética reflete a experiência dos usuários reais?

A pergunta tem duas partes. A primeira trata de três fatores que o grupo controla (tipo de página, perfil e horário) e é respondida pelas hipóteses H1 a H4. A segunda trata da validade da própria medição, isto é, se o que um teste de laboratório mostra se parece com o que o usuário real vive, e é respondida por H5. A segunda parte importa porque decide o que se pode fazer com os números da primeira: se a medição sintética não representa o campo, os valores absolutos deixam de servir, e só as comparações **relativas** (entre perfis, tipos e horários) são candidatas a resultado, com a ressalva de que a H5 também não validou a ordem das URLs (ver [§9.2](#92-síntese-o-que-o-estudo-mostrou)).

**Caminho escolhido.** O grupo mede o site **de fora**, sem acesso ao código nem à infraestrutura do Mercado Livre (ML), pela API do PageSpeed Insights (PSI), em execuções agendadas no GitHub Actions. A PSI roda o Lighthouse num servidor do Google e devolve, na mesma resposta, dados de campo de usuários reais do Chrome (o CrUX, dos últimos 28 dias). Por isso o desenho combina duas fontes: a medição sintética, que o grupo pode repetir e variar à vontade (perfil, tipo e horário), e o CrUX, que não se controla mas mostra a experiência real e serve de **verificação do instrumento** (H5). As alternativas consideradas foram rodar o Lighthouse localmente e rodá-lo no próprio GitHub Actions. A PSI foi escolhida porque a coleta fica automatizada e versionada e porque ela entrega o CrUX na mesma chamada ([design, §4](superpowers/specs/2026-11-16-mercadolivre-desempenho-acessibilidade-design.md#4-abordagens-consideradas)). O estudo compara só o ML, variando fatores, e não o ML com concorrentes: assim um único software fica sob controle e se reduz o risco de colidir com o objeto de outro grupo.

Como o objeto é um serviço de terceiros em produção, o estudo é um **quase-experimento de campo** ([§4](#4-classificação-nas-7-categorias-de-pesquisa)): o grupo escolhe os fatores e os horários, mas não randomiza as páginas e não controla o sistema.

## 3. Método

Esta seção descreve o que **foi feito**, inclusive onde a coleta se afastou do plano. As escolhas de método foram fixadas antes da coleta, na proposta de 17/11/2026 ([`proposta.md`](proposta.md)), e não mudaram depois de ver os dados. O que mudou na execução está em [3.1.5](#315-o-que-saiu-diferente-do-plano).

### 3.1 Desenho

#### 3.1.1 Objetos, fatores e variáveis

O estudo é um fatorial **3 × 2 × 2** (tipo de página × perfil × horário), com a home do ML como referência descritiva.

| Fator | Níveis | Unidade experimental |
|---|---|---|
| Tipo de página | categoria, busca, produto | **URL** (6 por tipo) |
| Perfil de dispositivo | móvel × desktop (parâmetro `strategy` da PSI) | medição |
| Horário | pico (execuções das 20h07 e 22h07 BRT) × madrugada (03h07 e 05h07 BRT) | medição |

- **Objetos.** São 19 URLs públicas, escolhidas por critério explícito e registradas antes da coleta em [`config/urls.csv`](../config/urls.csv): 6 categorias, 6 buscas por termo genérico (sem filtros), 6 produtos e a home. O critério de seleção, a data de cada escolha e as URLs reservas dos produtos estão em [`urls-selecao.md`](urls-selecao.md). A home não entra nos testes, só na descritiva. Os resultados valem para essas 19 páginas, e não para o catálogo (ver [§8](#8-limitações)).
- **Horários.** O pico às 20h07 e 22h07 e a madrugada às 03h07 e 05h07 BRT se apoiam no tráfego agregado do IX.br, que tem pico à noite e vale perto das 4 h ([`proposta.md`](proposta.md#horário-de-pico)). Esse tráfego é uma aproximação do uso residencial de internet no Brasil, e não dado do ML, que o grupo não encontrou. Os disparos ficam no minuto `:07` para fugir da fila do GitHub no início de cada hora. Cada execução é classificada pelo horário **real** de início: pico de 18h a 23h59 e madrugada de 0h a 7h59 (BRT). Uma execução fora dessas faixas é descartada.
- **Variáveis dependentes (primárias):** LCP (*Largest Contentful Paint*, o tempo até o maior elemento visível aparecer), TTFB (tempo até a primeira resposta do servidor, pela auditoria `server-response-time`) e número de auditorias automáticas de acessibilidade reprovadas. As demais métricas (FCP, Speed Index, TBT, peso, requisições e notas de 0 a 100) são **descritivas** e não entram em teste.
- **Variáveis independentes:** tipo de página, perfil e horário.
- **Controladas e registradas em cada linha:** versão do Lighthouse, URL final, status HTTP, horário real de início, posição da URL na ordem sorteada, dia da semana e dados de campo do CrUX ([`dados.md`](dados.md)).
- **Execução.** Cada execução faz 19 URLs × 2 perfis = 38 chamadas à PSI, **em sequência, em ordem sorteada**, com pelo menos 2 s entre elas e no máximo 2 novas tentativas por chamada com erro. A ordem sorteada evita que a mesma URL seja sempre medida primeiro.

#### 3.1.2 Hipóteses

Todas foram fixadas antes da coleta, são **bilaterais** e passam pela correção de Holm sobre os 5 testes primários, com α = 0,05. H1 e H3 têm uma direção esperada (móvel mais lento; pico mais lento), mas o teste bilateral não descarta o sentido oposto.

| | Hipótese de pesquisa | Métrica | Unidade de análise | Teste e tamanho de efeito |
|---|---|---|---|---|
| H1 | O LCP no perfil móvel difere do LCP no desktop | LCP | medição, com efeitos aleatórios de URL e de dia | modelo linear misto em log; razão móvel/desktop com IC 95% |
| H2 | O LCP difere entre categoria, busca e produto | LCP | URL (mediana por URL, n = 6 por tipo), **perfil móvel** | Kruskal-Wallis, ε², post-hoc de Dunn |
| H3 | O TTFB no pico difere do TTFB na madrugada | TTFB | medição, com efeitos aleatórios de URL e de dia | modelo linear misto em log; razão pico/madrugada com IC 95% |
| H4 | O nº de auditorias reprovadas difere entre os tipos | nº de reprovadas | URL (valor mais frequente por URL, n = 6 por tipo), **perfil móvel** | Kruskal-Wallis, ε², post-hoc de Dunn |
| H5 | O LCP sintético difere do p75 de LCP do CrUX | LCP | par por URL (18 URLs, perfil móvel) | Wilcoxon pareado, Spearman, Bland-Altman e kappa de Cohen nas categorias FAST/AVERAGE/SLOW |

H1 é verdadeira em parte **por construção**, porque o perfil móvel aplica limitação de rede e de CPU; o interesse está no tamanho da diferença, e não só no p-valor. H2 e H4 usam a URL como unidade porque as repetições da mesma URL não são amostras independentes, e tratá-las como tal seria pseudorreplicação.

#### 3.1.3 Plano de análise

1. **Filtro mínimo.** Entram só as linhas de disparos agendados, sem bloqueio, sem erro e dentro de uma das duas janelas. O dataset validado ([`data/processed/dataset.csv`](../data/processed/dataset.csv)) vem de [`scripts/validate.py`](../scripts/validate.py), com as regras de descarte e sinalização de [`proposta.md`](proposta.md#regras-de-validação).
2. **Modelos mistos (H1 e H3).** `log(métrica) ~ perfil × horário × tipo`, com efeitos aleatórios de URL e de dia e codificação de soma, de modo que o efeito de cada fator é estimado na média dos outros. O efeito sai como **razão** com IC de Wald. Em H1 e H3, a home fica de fora, e os testes usam 827 medições.
3. **Kruskal-Wallis (H2 e H4).** Aplicado sobre um valor por URL (n = 18, 6 por tipo), com ε² e IC percentil por bootstrap (2.000 reamostragens), e post-hoc de Dunn com Holm.
4. **Concordância (H5).** Wilcoxon pareado sobre a mediana do LCP sintético de cada URL e o p75 do CrUX da própria URL, mais Spearman, Bland-Altman e kappa nas categorias.
5. **Correção de Holm** sobre os 5 testes primários.
6. **Critério dos resíduos.** Se mais de 5% dos resíduos padronizados de um modelo misto passassem de ±3, o p primário viria de um modelo sobre postos alinhados (ART). O critério foi fixado antes de olhar os p-valores.
7. **Sensibilidade e apoio, fora do Holm:** H2 e H4 repetidos no desktop ([`sensibilidade_desktop.csv`](../analysis/out/sensibilidade_desktop.csv)) e Cliff's delta para perfil e horário sobre as medianas por URL ([`cliffs_delta.csv`](../analysis/out/cliffs_delta.csv)). Esses resultados apoiam a leitura, mas não substituem os testes primários.
8. **Poder.** Como a duração da coleta era fixa, uma simulação (reaproveitada do Lab 04) estimou o **menor efeito detectável** com poder 0,8: razão de 1,75 no LCP entre tipos (H2), de 1,50 nas reprovadas (H4) e de 1,12 no TTFB entre horários (H3) ([`poder/relatorio.md`](../analysis/out/poder/relatorio.md)). Com 6 URLs por tipo, H2 e H4 só enxergam diferenças grandes.

Os scripts são [`analysis/stats.py`](../analysis/stats.py) e [`analysis/analise.py`](../analysis/analise.py); o relatório gerado está em [`analysis/out/relatorio.md`](../analysis/out/relatorio.md).

#### 3.1.4 Período e volume da coleta

A coleta principal foi de **18/11/2026, 20h07, a 25/11/2026, 05h07 BRT**, e foi encerrada nessa data, sem extensão para a Black Friday ([`proposta.md`](proposta.md#extensão-da-coleta)). O plano previa 4 execuções por dia por 7 dias, ou 28 execuções e 1.064 medições. O dataset validado tem **23 execuções** (10 de pico e 13 de madrugada) e **873 linhas**, de 19/11 a 25/11, com pico só de 20/11 a 24/11 ([`relatorio.md`](../analysis/out/relatorio.md)). A conta fecha: 873 linhas no dataset, 1 excluída e 38 × 5 execuções ausentes somam as 1.064 previstas ([`anomalias.md`](anomalias.md#validação-da-coleta-principal-scriptsvalidatepy-b-7)). Todas as linhas usam o Lighthouse 13.6.0.

#### 3.1.5 O que saiu diferente do plano

| Desvio | O que aconteceu | Como foi tratado |
|---|---|---|
| **Execuções perdidas** | Previstas: 14 de pico e 14 de madrugada. **Ausentes: 5.** São as 4 de pico de 18/11 e 19/11 (20h07 e 22h07 de cada noite) e a de 03h07 de 20/11. As duas de pico de 18/11 não sumiram: o `schedule` do GitHub as atrasou em 5 a 7 h e elas foram medidas na madrugada de 19/11, onde ocupam as vagas de 03h07 e 05h07 (que não dispararam). Na noite de 19→20/11, o `schedule` disparou só duas vezes, e só a execução das 05h07 foi medida ([`anomalias.md`](anomalias.md), anomalias 1 e 2). Resultado: 28 − 5 = 23 execuções, 10 de pico e 13 de madrugada | As duas execuções atrasadas ficam no dataset com a janela do horário **real** (madrugada de 19/11). Nenhuma execução foi imputada. O resultado é um painel desbalanceado: 10 de pico × 13 de madrugada |
| **Agendador externo** | O `schedule` do GitHub se mostrou pouco confiável. Desde 19/11 cada horário ganhou várias tentativas, com um porteiro que mede só a primeira dentro de 60 min do horário nominal, e desde 20/11 os disparos vieram de um agendador externo que aciona o mesmo workflow ([`agendador.md`](agendador.md)). Das 23 execuções do dataset, 20 são de `gatilho=agendador` e 3 de `schedule` | O horário real de cada execução é gravado, e a janela vem dele. O desenho de medição não mudou |
| **CPU do perfil móvel** | O plano previa CPU 4× mais lenta. A PSI fixa o perfil móvel em 4G lento simulado (150 ms de RTT, 1.638,4 kb/s) e CPU **1,2×**, e não permite mudar isso ([`dados.md`](dados.md)). O 4× vem do [design, §5](superpowers/specs/2026-11-16-mercadolivre-desempenho-acessibilidade-design.md#5-desenho-do-estudo) e da [`proposta.md`](proposta.md) | O fator é chamado de **perfil**, e não de "celular". Os valores absolutos não são lidos como retrato do usuário (ver [3.4](#34-armadilhas-de-medição)) |
| **Piloto incorporado** | As primeiras execuções serviram de piloto e também compõem o dataset: as 2 execuções da noite de 18→19/11 ([`entrega-s1s2.md`](entrega-s1s2.md#piloto-incorporado)) | O piloto só calibrou a variância da simulação de poder; o desenho e os testes não mudaram |
| **Exclusões** | 1 linha excluída de 874 (`cat-3`, móvel, pico de 20/11, erro 400 da PSI depois de 3 tentativas, regra D2). Uma execução às 20h07 de 25/11, depois do fim da coleta, ficou fora do dataset pelo recorte de datas | Registradas em [`anomalias.md`](anomalias.md) (anomalia 3). Nenhuma linha foi bloqueada nem precisou de URL reserva |

### 3.2 GQM

Seguindo o template de Basili, o objetivo do estudo é:

| Elemento | Preenchimento |
|---|---|
| Analisar | o site do Mercado Livre (mercadolivre.com.br) |
| com o propósito de | caracterizar e comparar |
| com respeito a | desempenho de carregamento e acessibilidade |
| do ponto de vista | do usuário final |
| no contexto de | páginas públicas (categoria, busca, produto e home) medidas com perfis móvel e desktop, em horários de pico e de madrugada |

| Pergunta | Métricas | Hipótese |
|---|---|---|
| Q1. O perfil de dispositivo afeta o carregamento? | **LCP** (primária); FCP, Speed Index e TBT (descritivas) | H1 |
| Q2. O tipo de página afeta o desempenho? | **LCP** (primária); peso e nº de requisições (descritivas) | H2 |
| Q3. O horário de pico piora a resposta do servidor? | **TTFB** (primária) | H3 |
| Q4. Quantas barreiras de acessibilidade existem e onde? | **Nº de auditorias reprovadas** (primária); nota de acessibilidade (descritiva) | H4 |
| Q5. A medição sintética reflete a experiência dos usuários reais? | LCP sintético × p75 de LCP do CrUX; categoria do CrUX | H5 |

As métricas primárias foram escolhidas antes da coleta, e de propósito nenhuma é uma nota de 0 a 100 (ver [3.4](#34-armadilhas-de-medição)). Como complemento descritivo, o estudo calcula o SLI "fração das medições com LCP ≤ 2,5 s", derivado do limiar "bom" dos Core Web Vitals ([web.dev, LCP](https://web.dev/articles/lcp), acesso em 17/11/2026; ver [Referências](#referências)). Ele não entra em teste e não é lido como retrato do usuário (ver [§8](#8-limitações)).

### 3.3 Entidades, atributos e escalas

| Métrica | Entidade | Atributo | Direta / derivada | Escala | Estatísticas permitidas |
|---|---|---|---|---|---|
| TTFB | Recurso (infraestrutura do ML) | Externo: tempo de resposta do servidor | Direta | Razão | Todas (razões, média geométrica, testes paramétricos ou não) |
| LCP, FCP, Speed Index, TBT | Produto (página web) | Externo: tempo percebido | **Derivada**: a PSI simula a limitação de rede e CPU a partir de um carregamento | Razão | Todas, analisadas em escala log |
| Peso total, nº de requisições | Produto (página web) | Interno: tamanho | Direta | Razão | Todas |
| Nº de auditorias de acessibilidade reprovadas | Produto (página web) | Externo: barreiras detectáveis automaticamente | Direta (**contagem**) | Razão, discreta | Mediana, contagens, testes de postos |
| Nota de desempenho e de acessibilidade (0–100) | Produto | Externo, agregado | **Derivada** (soma ponderada de curvas) | Tratada como **ordinal** | Mediana, percentis, testes de postos. **Sem médias** |
| Categoria do CrUX (FAST/AVERAGE/SLOW) | Produto em uso | Externo: experiência do usuário | Derivada (p75 de campo) | Ordinal | Moda, proporções, kappa |
| p75 de LCP do CrUX | Produto em uso | Externo | Derivada (agregação de 28 dias) | Razão | Comparação pareada |

Consequências para a análise:

- Os tempos (razão) são analisados em escala log, e os efeitos saem como **razões** ("3,6 vezes mais lento"), que não dependem da unidade.
- A contagem de reprovadas é uma contagem de auditorias, **não** uma nota contínua de acessibilidade: quase não varia entre repetições da mesma URL, por isso H4 usa testes de postos sobre um valor por URL.
- As notas e a categoria do CrUX só aceitam mediana, percentis, proporções e testes de postos ou de concordância.

**Mapeamento na ISO/IEC 25010 (versão 2023).** Fonte: [ISO, ISO/IEC 25010:2023](https://www.iso.org/standard/78176.html), acesso em 17/11/2026.

| Característica | Subcaracterística | Métricas do estudo |
|---|---|---|
| Eficiência de desempenho | Comportamento temporal | TTFB, LCP, FCP, Speed Index, TBT |
| Eficiência de desempenho | Utilização de recursos | Peso total, nº de requisições |
| Capacidade de interação (que substitui "usabilidade" da versão 2011) | Inclusividade e assistência ao usuário | Nº de auditorias reprovadas, por tipo; nota de acessibilidade |

### 3.4 Armadilhas de medição

As três armadilhas do curso se aplicam ao estudo, e cada uma tem uma resposta no método. As ameaças correspondentes estão em [§7.3](#73-construto).

- **Lei de Goodhart** (quando uma medida vira meta, deixa de ser boa): a nota do Lighthouse é uma meta comum de equipes de front-end e pode ser melhorada com otimizações voltadas ao teste. Por isso as notas **não** são métricas primárias: o estudo testa tempos em ms e contagens, e confronta o LCP sintético com o CrUX (H5).
- **Lei de Campbell** (quanto mais um indicador guia decisões, mais ele é pressionado e distorcido): se a nota de acessibilidade guiasse decisões de produto, corrigiria-se só o que a ferramenta detecta. O estudo olha a contagem de auditorias reprovadas **por tipo de página**, e não só a nota, e fixou o critério de seleção das URLs antes da coleta, para que o próprio grupo não escolhesse páginas "boas" para o resultado.
- **Falácia de McNamara** (ficar só com o que é fácil de medir): as auditorias automáticas cobrem só parte do WCAG, e o perfil móvel é uma simulação, não um celular real. Por isso o documento declara que **nota e contagem de auditorias não são conformidade com o WCAG** e lista o que não é medido em [§8](#8-limitações).

### 3.5 Ética

As regras completas, com os `robots.txt` lidos e a conferência URL a URL, estão em [`etica.md`](etica.md) (registro de 18/11/2026).

- **`robots.txt`.** Os `robots.txt` dos 3 hosts (`www.`, `lista.` e `produto.mercadolivre.com.br`) foram lidos antes da coleta. Nenhuma das 25 URLs de `config/urls.csv` (as do estudo e as reservas) é proibida para `User-agent: *`, e nenhuma regra nomeia o PSI ou o Lighthouse. Quem carrega as páginas na coleta é a infraestrutura do Google, e o código do grupo não baixa páginas do ML, mas o grupo tratou a PSI como um robô seu e só pediu URLs permitidas.
- **No máximo 1 requisição por segundo.** As chamadas são sequenciais, com pelo menos 2 s entre elas, o que dá cerca de 0,0018 req/s por site em média. Esse é o limite do enunciado, cumprido com folga.
- **Sem teste de carga ou estresse.** O volume é fixo (38 chamadas por execução, 4 execuções por dia) e não foi aumentado para ganhar amostra.
- **Sem dados pessoais e sem login.** Só páginas públicas de catálogo. As capturas de tela são removidas do JSON do Lighthouse antes de publicar, a chave da API fica só num segredo do GitHub, e os JSONs brutos ficam numa release do repositório, fora do git ([`dados.md`](dados.md)).
- **Bloqueios.** Se a PSI fosse levada a uma tela de captcha, login ou erro, a linha seria marcada como bloqueada e descartada. Nunca se tentou contornar um captcha. Nenhuma linha foi bloqueada.
- **Limitação declarada: agentes de IA abriram páginas do ML.** Os três hosts do ML proíbem `ClaudeBot` e `Claude-User` no `robots.txt`. Em 17 e 18/11/2026, um agente Claude abriu páginas do ML pelo Chrome de um integrante, na seleção das URLs e na leitura dos `robots.txt`; o navegador envia o User-Agent normal do Chrome, e não o de Claude, mas o pedido do site alcança esse uso em espírito. Em 18/11/2026, às 19h13 BRT, um integrante autorizou um agente a fazer 1 chamada à PSI para a home, para gerar dados de teste; nesse caso quem carregou a página foi o Google. Desde então nenhum agente de IA abre páginas do ML: o que é preciso ver no site é feito à mão por um integrante, e as fontes do calendário promocional ([§7.5](#75-calendário-promocional-da-coleta)) foram lidas sem abrir o site. Detalhes e datas em [`etica.md`, §5](etica.md#5-achado-bloqueio-a-claudebot-e-claude-user).
- **Termos de uso.** Os Termos e Condições Gerais do ML **não foram lidos na fonte oficial**, e nenhuma cláusula é citada como confirmada. A leitura do grupo é que medir desempenho e acessibilidade por um carregamento da PSI, sem conta e sem guardar o conteúdo dos anúncios, fica fora do alvo de uma cláusula contra robôs e scraping, mas isso é uma interpretação ([`etica.md`, §6.1](etica.md#61-mercado-livre--termos-e-condições-gerais-de-uso-do-site)). Pelos Termos de Serviço das APIs do Google, guardar o JSON do Lighthouse também é uma interpretação do grupo (métricas e auditorias são o propósito da API).

## 4. Classificação nas 7 categorias de pesquisa

A classificação parte da v1, escrita antes da coleta ([`proposta.md`](proposta.md#classificação-nas-7-categorias-de-pesquisa-v1) e [`entrega-s1s2.md`](entrega-s1s2.md#classificação-nas-7-categorias-de-pesquisa-v1)), e foi revista à luz dos resultados da análise completa ([`../analysis/out/relatorio.md`](../analysis/out/relatorio.md)). Os nomes das 7 categorias seguem o enunciado (natureza, objetivos, abordagem, procedimentos, tempo, controle e nível de evidência, `Lab05Medicao.pdf`, §3). Cada linha liga a classificação a pelo menos um resultado concreto e diz o que mudou desde a v1.

| Categoria | Classificação final | Justificativa | Resultado que sustenta | O que mudou desde a v1 |
|---|---|---|---|---|
| **Natureza** | Aplicada | Gera conhecimento sobre um software em produção, para quem usa e para quem mantém o site. Não busca teoria geral sobre desempenho web | Os resultados são diretamente acionáveis pelo ML: as páginas de categoria têm **2** auditorias de acessibilidade reprovadas, contra **4** na busca e **4** no produto no móvel (H4: ε² = 0,75, p de Holm = 0,005) ([`tabela_hipoteses.csv`](../analysis/out/tabela_hipoteses.csv), [`relatorio.md`](../analysis/out/relatorio.md)). É um resultado relativo (entre tipos de página), que não depende do valor absoluto do instrumento sintético | Nada mudou. Os resultados confirmam o caráter aplicado: o que o estudo produz são diagnósticos de um sistema específico |
| **Objetivos** | Descritiva, com componente explicativo confirmado só para dois fatores | Descritiva porque caracteriza desempenho e acessibilidade por tipo, perfil e horário (Q1–Q4). O componente explicativo ficou restrito: só o **perfil** explica o LCP (H1) e só o **tipo de página** explica as reprovadas (H4). H2 foi inconclusivo no móvel (ε² = 0,075, IC de 0,006 a 0,651), e o desktop mostra diferença de LCP entre tipos (ε² = 0,53, p = 0,011, sensibilidade); H3 não mostrou efeito de horário além de ~13%. "Explicativo" aqui é associação entre fator e métrica, não causa: o LCP em dois níveis das categorias foi descrito, mas a causa não foi investigada | H1: razão móvel/desktop = 3,58 (IC 3,44–3,72); H4: ε² = 0,75; H2: p = 0,529 no móvel e p = 0,011 no desktop; H3: razão 1,047 (IC 0,971–1,128), p = 0,233 ([`tabela_hipoteses.csv`](../analysis/out/tabela_hipoteses.csv), [`sensibilidade_desktop.csv`](../analysis/out/sensibilidade_desktop.csv)) | **Mudou.** A v1 dizia "descritiva e explicativa", supondo que tipo, perfil e horário explicariam a variação (H1–H4). Com 2 de 4 hipóteses sem rejeição, o estudo é sobretudo descritivo. O componente explicativo fica **confirmado** para perfil × LCP e tipo × acessibilidade, **indeterminado** para tipo × LCP e sem efeito detectável de horário × TTFB |
| **Abordagem** | Quantitativa | Todas as métricas são numéricas (ms, contagens, categorias do CrUX), e a análise usa estatística descritiva, testes de hipótese e tamanho de efeito. Não houve dado qualitativo (entrevista, observação) | 873 medições de 23 execuções; 5 testes com Holm, razões com IC, ε² e Cliff's delta com IC por bootstrap, kappa ([`relatorio.md`](../analysis/out/relatorio.md), [`cliffs_delta.csv`](../analysis/out/cliffs_delta.csv)) | Nada mudou. Os resultados não trouxeram nada que pedisse um componente qualitativo dentro do escopo coletado |
| **Procedimentos** | Quase-experimento de campo, com análise de dados de operação (CrUX) | O grupo escolhe os fatores e níveis (perfil, horário, tipo), mas os objetos (URLs) são escolhidos por critério, sem randomização, e o sistema não é controlado. O CrUX traz dados de operação de usuários reais. Com os resultados, o CrUX passou a ter outro papel: em vez de complemento, ele é a **verificação do instrumento sintético** | H5: o LCP sintético móvel fica em média **1.964 ms** acima do p75 do CrUX, com Spearman ρ = 0,046 e kappa = −0,095 (Wilcoxon p < 0,001). O fator manipulado (perfil) tem o maior efeito do estudo: Cliff's delta = 1,00, todas as 18 URLs mais lentas no móvel ([`tabela_hipoteses.csv`](../analysis/out/tabela_hipoteses.csv), [`cliffs_delta.csv`](../analysis/out/cliffs_delta.csv)) | A classificação não mudou. A justificativa mudou: a análise de dados de operação deixou de ser só triangulação e mostrou que os valores absolutos do instrumento sintético não representam o usuário real |
| **Tempo** | Longitudinal curto (medidas repetidas por 7 dias), com painel desbalanceado | Medidas repetidas da mesma amostra de URLs ao longo da semana de 18/11 a 25/11/2026, duas vezes no pico e duas na madrugada. A dimensão temporal é usada no modelo como efeito aleatório de dia, mas a semana é curta demais para falar em tendência | 23 de 28 execuções previstas (10 de pico e 13 de madrugada), com dados de 19/11 a 25/11 e pico só de 20/11 a 24/11 ([`relatorio.md`](../analysis/out/relatorio.md), [`anomalias.md`](anomalias.md)). Sinal indireto de variação entre dias: a mediana do peso das páginas móveis subiu para 2.129 e 2.138 KiB em 24–25/11 ([`anomalias.md`](anomalias.md#campanhas-e-banners-em-2425112026-b-6)) | A classificação não mudou. A v1 previa "4 vezes por dia durante 7 dias"; a final registra o desbalanceamento real (23 de 28 execuções) e que pico e madrugada não cobrem os mesmos dias |
| **Controle** | Parcial | O grupo controla as URLs, os horários, o perfil, a ordem das chamadas (sorteada) e a versão do instrumento registrada. Não controla o ML (deploys, campanhas), a infraestrutura da PSI nem o agendador do GitHub | O que o grupo controlava ficou estável: Lighthouse 13.6.0 em todas as linhas, nenhuma URL reserva, 1 linha excluída em 874 ([`relatorio.md`](../analysis/out/relatorio.md), [`anomalias.md`](anomalias.md#validação-da-coleta-principal-scriptsvalidatepy-b-7)). O que não controlava falhou ou variou: o `schedule` do GitHub perdeu 5 execuções, e houve cupom ou campanha relatada por terceiros em cada um dos 8 dias do período (7 com execuções; as fontes de 18/11 e 19/11 são fracas) ([`ameacas.md`](ameacas.md#2-calendário-promocional-do-mercado-livre-durante-a-coleta)) | A classificação não mudou. A justificativa ganhou o agendador como fator não controlado, que a v1 não previa |
| **Nível de evidência** | Moderado no conjunto, mas diferente por hipótese: **forte** para H1 e H4, **moderado** para o nulo de H3, **fraco (inconclusivo)** para H2; os valores absolutos de LCP têm evidência fraca como retrato do usuário (H5) | Ganha força com o desenho fatorial, as repetições, os testes fixados a priori, a correção de Holm e a triangulação com o CrUX. Perde com a falta de randomização, a semana atípica, a medição sintética e as 6 URLs por tipo | H1: IC 3,44–3,72 e Cliff's delta 1,00; H4: ε² = 0,75 (IC 0,73–0,91), igual no desktop (p = 0,001); H3: IC 0,971–1,128, que exclui uma piora maior que 13% no pico; H2: ε² = 0,075 com IC de 0,006 a 0,651, e o desktop dá o resultado oposto (p = 0,011) ([`tabela_hipoteses.csv`](../analysis/out/tabela_hipoteses.csv), [`sensibilidade_desktop.csv`](../analysis/out/sensibilidade_desktop.csv)); H5: kappa = −0,095 | **Mudou.** A v1 dava um "moderado" único. A final gradua por hipótese, porque os resultados mostraram efeitos muito nítidos (H1, H4), um nulo informativo (H3) e um resultado inconclusivo que depende do perfil (H2) |

**Pendência mantida:** os slides da Aula 8 não estão no repositório. As categorias seguem os nomes do enunciado; um integrante humano deve conferir se as opções de cada categoria (por exemplo, "quase-experimento" e "longitudinal") batem com a nomenclatura da aula.

## 5. Resultados

> _Pendente: #29 (B-10) — descritiva, testes de hipótese e tamanho de efeito, a partir de `analysis/out/`._

## 6. Reaproveitamento dos Labs 01–04

> _Pendente: #29 (B-10) — tabela do que foi reaproveitado de cada laboratório (design §5.12)._

## 7. Ameaças à validade

Esta seção resume as ameaças. A tabela completa, com as 21 ameaças, o resultado que confirma ou afasta cada uma, a mitigação e a origem, está em [`ameacas.md`](ameacas.md) (versão final, 02/12/2026). São **7 de conclusão, 6 internas, 6 de construto e 2 externas**: 9 novas em relação ao design, 8 atualizadas e 4 como no design. Com a análise completa, 11 se confirmaram, 3 não se concretizaram, 2 foram mitigadas como planejado, 1 ficou em aberto, 2 seguem sem mudança e 2 são novas da versão final.

### 7.1 Conclusão

| Ameaça | O que os resultados mostraram | Mitigação |
|---|---|---|
| Baixo poder em H2 e H4 (6 URLs por tipo; efeito mínimo detectável de 1,75 em H2 e 1,50 em H4) | H2 inconclusivo: ε² = 0,075, IC de 0,006 a 0,651. H4 rejeitou mesmo assim (ε² = 0,75) | Tamanho de efeito com IC; H2 lido como "diferença menor do que o desenho vê", não como igualdade |
| O resultado de H2 depende do perfil | Desktop: p = 0,011, ε² = 0,53; móvel: p = 0,529 ([`sensibilidade_desktop.csv`](../analysis/out/sensibilidade_desktop.csv)) | Manter o móvel como primário (fixado a priori); desktop fora do Holm |
| Perda de execuções e desbalanceamento (23 de 28; 10 de pico × 13 de madrugada) | O IC de H3 (0,971–1,128) implica um efeito detectável perto de 1,11, da ordem do 1,12 simulado | Modelo misto com células desbalanceadas; n por célula; sem imputação |
| LCP em dois níveis nas categorias (móvel) | Confirmado: IQR de 6.906 e 6.746 ms; só 0,5% dos resíduos de H1 além de ±3, sem acionar o ART | Mediana por URL e Kruskal-Wallis em H2; critério do ART fixado a priori |
| Parâmetros de variância do piloto instáveis | Sem sinal de mudança de ordem nas métricas primárias: IQRs e ε² da coleta completa próximos aos do piloto. A exceção é o LCP das categorias no desktop (IQR de 93 → 432 ms), que afeta só a sensibilidade; a decomposição da variância não foi refeita | Ler o efeito mínimo como ordem de grandeza |
| Pseudorreplicação; comparações múltiplas | Mitigadas: URL como unidade em H2/H4; Holm não mudou nenhuma decisão | Agregação por URL; efeitos aleatórios; Holm sobre os 5 testes |

### 7.2 Interna

| Ameaça | O que os resultados mostraram | Mitigação |
|---|---|---|
| Esquenta da Black Friday durante toda a coleta | Cupom ou campanha relatada por terceiros em cada um dos 8 dias do período (7 com execuções; as fontes de 18/11 e 19/11 são fracas) (§7.5); sinal indireto de páginas mais pesadas em 24–25/11, sem teste | Calendário registrado; efeito aleatório de dia; conclusões limitadas à semana de esquenta |
| Pico e madrugada cobrem dias diferentes (pico só de 20/11 a 24/11) | Em aberto; como H3 não rejeitou H0, a ameaça só poderia ter mascarado um efeito | Efeito aleatório de dia. **Sugestão não executada:** H3 só com 20–24/11, fora do Holm |
| Atraso ou perda do agendamento; execução fora do recorte | 5 execuções perdidas, 2 remanejadas para a madrugada, 1 fora do recorte excluída; a reconciliação fecha | Janela pelo horário real; porteiro; agendador externo; validação |
| Falha da PSI | 1 linha em 874 (0,1%), nenhuma execução perdida por erro | Descarte pela regra D2; taxa relatada sobre a coleta bruta |
| Mudanças no site; mudança de versão do Lighthouse | Não se concretizaram: nenhuma URL reserva; Lighthouse 13.6.0 em todas as linhas | Registro de anomalias; URLs reservas; `lighthouseVersion` gravado |

### 7.3 Construto

| Ameaça | O que os resultados mostraram | Mitigação |
|---|---|---|
| "Perfil móvel" é limitação simulada (4G lento e CPU 1,2×), não um celular real | A razão de 3,58 em H1 mede o perfil da PSI, não um celular real | Chamar o fator de *perfil*; usar só comparações relativas |
| TTFB pequeno e ruidoso, provavelmente de borda (CDN) | Medianas de 9 a 28 ms nos tipos testados; H3 sem efeito | Ler H3 como TTFB visto do ponto de teste, não como carga do back-end |
| LCP sintético × usuário real | Confirmado por H5: 1.964 ms acima do p75 do CrUX, ρ = 0,046, kappa = −0,095 | Sintético só para comparar fatores; CrUX como referência de campo |
| Contagem de reprovadas trata auditorias diferentes como iguais | H4 mostra menos regras violadas nas categorias, não "mais acessível" | Ler H4 como contagem. **Sugestão não executada:** listar as auditorias reprovadas por tipo |
| Nota ≠ WCAG; Goodhart, Campbell e McNamara | Sem mudança: nenhuma métrica primária é nota | Métricas brutas como primárias; declarar o que não é medido |

### 7.4 Externa

| Ameaça | O que os resultados mostraram | Mitigação |
|---|---|---|
| O teste da PSI roda na América do Norte | Confirmada; H5 mostra que os valores absolutos não representam o campo | Só diferenças relativas; CrUX para a experiência real |
| 19 URLs populares e uma semana atípica não representam o catálogo nem o ano | Confirmada; o IC largo do ε² de H2 mostra o peso de poucas URLs | Critério de seleção explícito; conclusões limitadas a páginas populares na semana anterior à Black Friday de 2026 |

### 7.5 Calendário promocional da coleta

A coleta **não** foi estendida (decisão da #19): terminou em 25/11 às 05h07. O calendário observado vai até 25/11, e todos os dias têm fonte de terceiros. As fontes foram lidas sem abrir o site do ML, que bloqueia agentes no `robots.txt` ([`etica.md`](etica.md) §5). Os detalhes, os códigos e as observações sobre as fontes estão em [`ameacas.md`, §2](ameacas.md#2-calendário-promocional-do-mercado-livre-durante-a-coleta).

| Data | Execuções no dataset | Campanha relatada | Fonte (acesso) |
|---|---|---|---|
| 18/11 (qua) | nenhuma | Página de cupons da Black November e Black Friday publicada | [Seletronic](https://seletronic.com.br/cupom-mercado-livre-hoje-black-november-black-friday-2026/) (25/11/2026) |
| 19/11 (qui) | 2 de madrugada | Cupom de 10% "liberado hoje" (matéria com termos contraditórios) | [MKT Esportivo](https://www.mktesportivo.com/2026/11/cupom-mercado-livre-liberado-hoje-tem-10-com-ate-200-de-desconto-19-11/) (02/12/2026) |
| 20/11 (sex) | 1 de madrugada e 2 de pico | 20% OFF sem valor mínimo no Esquenta Black Friday | [Seletronic](https://seletronic.com.br/mercado-livre-cupom-desconto-20-off-sem-minimo-lista-especial-esquenta-black-friday/) (02/12/2026) |
| 21/11 (sáb) | 2 + 2 | R$ 200 OFF em tecnologia e 15% OFF em casa | [Seletronic](https://seletronic.com.br/mercado-livre-novos-cupons-200-off-tecnologia-15-off-casa-black-friday/) (25/11/2026) |
| 22/11 (dom) | 2 + 2 | Três cupons para todo o site, até R$ 230 OFF | [Seletronic](https://seletronic.com.br/mercado-livre-novos-cupons-ate-230-off-todo-site-black-friday/) (25/11/2026) |
| 23/11 (seg) | 2 + 2 | 10% OFF acima de R$ 199 | [MKT Esportivo](https://www.mktesportivo.com/2026/11/cupom-mercado-livre-hoje-23-11-ate-100-reais-de-desconto-com-o-cupom-10-off/) (25/11/2026) |
| 24/11 (ter) | 2 + 2 | 10% OFF "na reta final para a Black Friday" | [MKT Esportivo](https://www.mktesportivo.com/2026/11/cupom-mercado-livre-hoje-24-11-10-de-desconto-com-ate-200-reais-liberados/) (25/11/2026) |
| 25/11 (qua) | 2 de madrugada | Seis cupons "no esquenta Black Friday" | [MKT Esportivo](https://www.mktesportivo.com/2026/11/cupom-mercado-livre-hoje-25-11-6-codigos-libertados-no-esquenta-black-friday/) (25/11/2026) |
| 26–28/11 | fora da coleta | Pré Black Friday, **Black Friday (27/11)** e cupons do sábado; só contexto | ver [`ameacas.md`, §2](ameacas.md#depois-da-coleta-só-contexto) |

"2 + 2" = 2 execuções de madrugada e 2 de pico. Há cupom ou campanha relatada por terceiros em cada um dos 8 dias do período (7 com execuções; as fontes de 18/11 e 19/11 são fracas). Os cupons mostram que havia campanha ou cupom ativo, mas não dizem se as 19 URLs medidas exibiam banners.

## 8. Limitações

Esta seção reúne o que limita o estudo como um todo. A tabela das 21 ameaças, com o que os resultados mostraram e a mitigação de cada uma, está na [§7](#7-ameaças-à-validade) e em [`ameacas.md`](ameacas.md); aqui ficam o resumo por tipo, as limitações que não são ameaças de validade e, no fim, o que os resultados **não** permitem afirmar. O que não se pode afirmar sobre o **impacto** para quem usa o site fica na [§10](#10-o-que-isso-significa-para-quem-usa).

### 8.1 Resumo por tipo de ameaça

- **Conclusão** ([§7.1](#71-conclusão), [`ameacas.md`, Conclusão](ameacas.md#conclusão)). São só 6 URLs por tipo, então H2 e H4 só detectam diferenças grandes: o desenho tem poder para uma razão de 1,75 no LCP e de 1,50 nas reprovadas. O resultado confirmou o problema em H2, cujo intervalo de confiança do ε² vai de 0,006 a 0,651 e não decide. As 23 execuções (em vez de 28), com 10 de pico e 13 de madrugada, deixam o painel desbalanceado e a precisão de H3 um pouco menor que a simulada. O LCP das categorias no móvel alterna entre dois níveis (perto de 3 s e perto de 10 s), o que espalha os valores. Os IC por bootstrap de H2 e H4 vêm de 18 URLs e são uma ordem de grandeza do efeito, e não um valor preciso.
- **Interna** ([§7.2](#72-interna), [`ameacas.md`, Interna](ameacas.md#interna)). A coleta inteira caiu na semana de "esquenta" da Black Friday, com cupom ou campanha relatada por terceiros em cada um dos 8 dias do período, e não existe um dia "sem campanha" para comparar. Pico e madrugada cobrem dias diferentes (pico só de 20/11 a 24/11), e a sensibilidade de H3 só com os dias que têm as duas janelas **não foi feita**. Não houve randomização das páginas nem controle do ML, da infraestrutura da PSI ou do agendador do GitHub.
- **Construto** ([§7.3](#73-construto), [`ameacas.md`, Construto](ameacas.md#construto)). O "perfil móvel" é uma simulação (4G lento e CPU 1,2×), e não um celular real. O LCP sintético não concorda com o do campo (H5). O TTFB é pequeno (medianas de 9 a 28 ms nos tipos testados) e provavelmente vem de um ponto de borda, então mede a resposta vista do ponto de teste, e não a carga do servidor do ML. A contagem de auditorias reprovadas trata auditorias diferentes como equivalentes, e nenhuma métrica do estudo é conformidade com o WCAG.
- **Externa** ([§7.4](#74-externa), [`ameacas.md`, Externa](ameacas.md#externa)). O teste da PSI roda na América do Norte, mesmo quando o disparo é feito do Brasil (observado nas 3 execuções manuais da PSI web em 19/11, em [`dados.md`](dados.md); o resultado da API não informa o local do navegador). As 19 URLs são páginas populares, escolhidas por critério, e a semana é atípica. Os resultados não representam o catálogo, o ano nem outros sites.

### 8.2 Outras limitações

- **Instrumento.** Só há uma ferramenta (Lighthouse, pela PSI, na versão 13.6.0), e o estudo não a comparou com outra. A PSI não devolve o título da página, e o campo `titulo` ficou vazio em todas as linhas, então não há como saber, pelos dados, se uma página exibia um banner de campanha. O grupo também **não viu** as páginas durante a coleta, porque nenhum agente de IA pode abrir o site do ML ([§3.5](#35-ética)).
- **Checagem de localização.** A comparação entre a PSI web disparada do Brasil e a API foi feita só com a home e mistura a origem com o horário (as execuções do Actions foram de madrugada e as manuais, de manhã), então não separa o efeito do local do teste ([`dados.md`](dados.md)).
- **Piloto incorporado.** As duas primeiras execuções serviram de piloto e também compõem o dataset. Isso não altera o desenho nem os testes, mas a variância que calibrou a simulação de poder vem de poucas execuções e de poucos dias.
- **Sugestões não executadas.** (a) H3 só com 20/11 a 24/11; (b) a lista das auditorias reprovadas por tipo, que diria **quais** regras falham em cada tipo de página. Ambas estão registradas em [`ameacas.md`](ameacas.md) e não entram nas conclusões.
- **Ética e termos.** Agentes de IA abriram páginas do ML em 17 e 18/11/2026 e fizeram uma chamada à PSI para a home em 18/11 (descritos em [§3.5](#35-ética)), apesar do bloqueio a `ClaudeBot` e `Claude-User` no `robots.txt`. Os Termos e Condições Gerais do ML **não foram lidos na fonte oficial**, então não se pode afirmar que a medição automatizada esteja fora de todas as cláusulas, e guardar o JSON do Lighthouse segue uma interpretação do grupo dos termos das APIs do Google ([`etica.md`](etica.md)).
- **Fontes do calendário.** O calendário promocional vem de sites de terceiros (cupons), não do ML. As fontes de 18/11 e de 19/11 são fracas ([§7.5](#75-calendário-promocional-da-coleta)).

### 8.3 O que não é possível afirmar a partir dos resultados

1. **Valores absolutos de LCP ou de TTFB como o que o usuário brasileiro vê.** O teste é simulado, roda na América do Norte e, em H5, diferiu do campo em 1.964 ms em média, com limites de concordância de −1.836 a 5.764 ms ([`tabela_hipoteses.csv`](../analysis/out/tabela_hipoteses.csv)). Isso vale também para o SLI: a fração de medições com LCP ≤ 2,5 s é um número do instrumento sintético, e não a fração de usuários com boa experiência.
2. **Que as páginas de categoria, busca e produto têm o mesmo LCP, ou que diferem, no móvel.** H2 foi inconclusivo: o p não significativo não prova igualdade, e o desktop (fora do Holm) detectou diferença.
3. **Que o horário não afeta o desempenho.** O que se testou foi o TTFB sintético, que é pequeno e provavelmente de borda. O LCP por horário aparece só na descritiva, sem teste, e a ameaça de que pico e madrugada cobrem dias diferentes ficou em aberto.
4. **Que uma página é "mais acessível" ou que cumpre o WCAG.** A contagem de auditorias reprovadas é de regras automáticas, trata regras diferentes como iguais e deixa de fora o que a ferramenta não vê: leitor de tela real, navegação por teclado em fluxos completos e compreensão do conteúdo. Nota de acessibilidade e contagem **não** são conformidade com o WCAG.
5. **A causa** de qualquer diferença. Os resultados são associações entre fator e métrica. O estudo não investigou por que as categorias têm menos auditorias reprovadas, nem por que o LCP das categorias alterna entre dois níveis.
6. **O efeito da Black Friday ou das campanhas.** Não há medição fora do período de campanha para comparar, e a Black Friday em si (27/11) ficou fora da coleta.
7. **Generalização.** Os resultados valem para 19 páginas populares do ML na semana de 18 a 25/11/2026, medidas pela PSI. Não valem para o resto do catálogo, outras épocas do ano, o aplicativo do ML, usuários logados, outros países ou outros sites.
8. **Qualquer tendência no tempo.** Uma semana não basta para falar em tendência, só em variação entre dias.
9. **Que a ordem das URLs ou dos tipos pelo LCP sintético seja a do campo.** A H5 não achou correlação entre as duas medidas (ρ = 0,046).
10. **O que o perfil móvel mostraria num celular real em rede brasileira.** O fator "perfil" mistura a limitação de rede e a de CPU simuladas, e o estudo não separou as duas.

## 9. O que o estudo mostrou?

A pergunta era se o desempenho e a acessibilidade do site do Mercado Livre variam com o perfil, o tipo de página e o horário, e se a medição sintética reflete a experiência real. Os números abaixo vêm de [`tabela_hipoteses.csv`](../analysis/out/tabela_hipoteses.csv), [`relatorio.md`](../analysis/out/relatorio.md), [`sensibilidade_desktop.csv`](../analysis/out/sensibilidade_desktop.csv) e [`cliffs_delta.csv`](../analysis/out/cliffs_delta.csv). Os testes são bilaterais, com Holm sobre os 5 primários (α = 0,05). A força da evidência de cada hipótese segue a [§4](#4-classificação-nas-7-categorias-de-pesquisa).

### 9.1 Hipótese por hipótese

| | Em linguagem simples | Estatística | p (Holm) | Tamanho de efeito (IC 95%) | Evidência |
|---|---|---|---|---|---|
| **H1** | O perfil móvel carrega bem mais devagar que o desktop | modelo misto, n = 827 medições | < 0,001 (< 0,001) | razão móvel/desktop = **3,58** (3,44 a 3,72); Cliff's delta = 1,00 (1,00 a 1,00) | forte, mas em parte por construção |
| **H2** | No móvel, **não dá para dizer** se o LCP muda com o tipo de página | Kruskal-Wallis, H = 1,27, n = 18 URLs | 0,529 (0,529) | ε² = 0,075 (0,006 a 0,651) | fraca: inconclusivo |
| **H3** | Não se achou piora do TTFB no pico | modelo misto, n = 827 medições | 0,233 (0,466) | razão pico/madrugada = **1,047** (0,971 a 1,128); Cliff's delta = 0,069 (−0,072 a 0,232) | moderada: nulo com IC |
| **H4** | As páginas de categoria têm menos auditorias de acessibilidade reprovadas | Kruskal-Wallis, H = 12,79, n = 18 URLs | 0,002 (**0,005**) | ε² = **0,753** (0,727 a 0,914) | forte quanto ao sentido |
| **H5** | O LCP do teste de laboratório não acompanha o dos usuários reais | Wilcoxon pareado, n = 18 URLs | < 0,001 (< 0,001) | diferença média de 1.964 ms (limites de concordância de −1.836 a 5.764); Spearman ρ = 0,046; kappa = −0,095 | forte contra a validade dos valores absolutos |

**H1: o perfil importa muito, e isso era esperado.** O LCP no perfil móvel é 3,58 vezes o do desktop (IC de 3,44 a 3,72), na média dos tipos e dos horários, e todas as 18 URLs foram mais lentas no móvel (Cliff's delta = 1,00). Rejeita-se H0. Como o perfil móvel aplica, por construção, rede lenta e CPU limitada simuladas (4G lento e CPU 1,2×), o resultado diz que o **perfil da PSI** pesa muito, e não o que um celular real viveria, e o estudo não separa rede de CPU.

**H2: inconclusivo no móvel.** Não se rejeita H0 (p = 0,529), mas isso **não** mostra que os tipos são iguais: o IC do ε² vai de 0,006 a 0,651, de "quase nenhuma diferença" a "grande", e o desenho com 6 URLs por tipo só detecta uma razão de 1,75 ou mais. O desktop, que é uma sensibilidade fora do Holm, detectou diferença (H = 8,98, p = 0,011, ε² = 0,53), e nas medianas as categorias são as mais rápidas. Os dois perfis dão respostas opostas, e a leitura mais honesta é "o dado não decide". Uma explicação compatível é o LCP das categorias no móvel alternar entre dois níveis (perto de 3 s e de 10 s), que espalha os valores; ela não foi testada.

**H3: sem efeito detectável do horário no TTFB.** A razão de 1,047 tem IC de 0,971 a 1,128, que exclui uma piora do pico maior que cerca de 13% (e uma melhora maior que cerca de 3%). O estudo não fixou antes uma margem de equivalência, então este é um **nulo com limite de tamanho**, e não uma prova de que os horários são iguais. O TTFB medido é pequeno (medianas de 9 a 28 ms) e provavelmente de borda, de modo que 13% são poucos milissegundos, e o resultado não diz nada sobre a carga do servidor do ML. A ameaça de que pico e madrugada cobrem dias diferentes ficou em aberto, mas só poderia ter mascarado um efeito.

**H4: o maior efeito do estudo, e o resultado relativo mais útil.** As categorias têm **2** auditorias reprovadas (mediana), contra **4** na busca e **4** no produto no móvel. A diferença é grande (ε² = 0,75) e sobrevive ao Holm (p = 0,005). No post-hoc, a categoria difere da busca (p de Holm = 0,002) e do produto (0,014), e busca e produto não diferem entre si (0,499). O desktop dá o mesmo sentido (p = 0,001, ε² = 0,79). Isto é uma **contagem de regras automáticas violadas**: diz que as categorias violam menos regras, e não que são "mais acessíveis" nem que cumprem o WCAG. O sentido da diferença é firme; o tamanho exato é ordem de grandeza, porque vem de 6 URLs por tipo.

**H5: a medição sintética não representa o campo.** O LCP sintético móvel fica, em média, 1.964 ms acima do p75 do CrUX, e o viés é quase sempre no mesmo sentido: em 17 das 18 URLs o LCP sintético fica acima do p75 do CrUX, e só `bus-1` fica abaixo (cerca de −300 ms). O tamanho do viés varia muito por URL, de perto de zero a cerca de +8.100 ms (`cat-1`); esses extremos e a contagem foram recalculados a partir de [`data/processed/dataset.csv`](../data/processed/dataset.csv) (mediana do LCP sintético móvel por URL menos o p75 do CrUX) e não estão em `analysis/out/`. Os **limites de concordância** de Bland-Altman, que não são a faixa observada, são −1.836 a 5.764 ms. Não há correlação entre as duas medidas (ρ = 0,046) nem concordância nas categorias FAST/AVERAGE/SLOW (kappa = −0,095). Todas as 18 URLs têm dado de campo da própria URL. A consequência prática é a regra deste estudo: valores absolutos do LCP sintético **não** retratam o usuário.

### 9.2 Síntese: o que o estudo mostrou

1. **O perfil de dispositivo é o fator dominante.** O perfil móvel da PSI leva cerca de 3,6 vezes o tempo do desktop, em todas as páginas medidas. É o resultado mais nítido do estudo, embora em parte esperado pela forma como o perfil é construído.
2. **O tipo de página importa para a acessibilidade, e para o desempenho ainda não sabemos.** As páginas de categoria violam menos regras automáticas de acessibilidade que a busca e o produto, com efeito grande. Para o LCP, o móvel é inconclusivo, e o desktop sugere que as categorias são mais rápidas.
3. **Não se achou efeito do horário** no TTFB sintético acima de cerca de 13%, o que limita o tamanho de um efeito, mas não prova que ele não existe.
4. **A medição sintética não substitui o campo.** O LCP de laboratório não concorda com o CrUX: não há correlação entre as URLs (ρ ≈ 0) e o viés varia muito de uma URL para outra. Por isso os valores absolutos de LCP e TTFB não são retrato do usuário brasileiro. As comparações relativas (razão entre perfis, contagens por tipo) são as menos expostas ao viés do instrumento, mas a H5 **não as validou**. A ressalva pesa mais sobre qualquer ordenação de URLs ou de tipos pelo LCP sintético, como a sensibilidade de H2 no desktop. A razão de H1 é um efeito do próprio perfil da PSI, e H3 e H4 não dependem do LCP, mas também não foram confrontadas com o campo.

**Em uma frase:** o estudo mostrou, com evidência forte, que o perfil móvel é muito mais lento que o desktop e que as páginas de categoria do ML têm menos auditorias automáticas de acessibilidade reprovadas, não achou efeito do horário no TTFB, deixou em aberto se o tipo de página muda o LCP e mostrou que os valores absolutos do teste sintético não devem ser lidos como a experiência do usuário.

**Vale só para** 19 páginas populares na semana de esquenta da Black Friday de 2026, medidas pela PSI, e dentro dos limites da [§8](#8-limitações). O significado desses achados para quem usa o site está na [§10](#10-o-que-isso-significa-para-quem-usa).

## 10. O que isso significa para quem usa?

> _Pendente: #32 (C-8) — estimativa de impacto em números do mundo real e o que não é possível afirmar._

## Referências

> _Cada issue acrescenta aqui as referências que citar._

**Método (§3; #27).**

- web.dev. "Largest Contentful Paint (LCP)". <https://web.dev/articles/lcp>. Acesso em 17/11/2026.
- ISO. ISO/IEC 25010:2023, *Systems and software engineering — Product quality model*. <https://www.iso.org/standard/78176.html>. Acesso em 17/11/2026.
- IX.br (NIC.br). "Tráfego total (Todos IX.br)". <https://ix.br/agregado/>. Acesso em 18/11/2026.
- RFC 9309, *Robots Exclusion Protocol*. <https://www.rfc-editor.org/rfc/rfc9309>. Acesso em 18/11/2026 (ver [`etica.md`](etica.md)).

**Calendário promocional (§7.5; #26).** Fontes de terceiros; nenhuma página do Mercado Livre foi aberta.

- Seletronic. Cupons ativos da Black November e da Black Friday 2026, 18/11/2026. <https://seletronic.com.br/cupom-mercado-livre-hoje-black-november-black-friday-2026/>. Acesso em 25/11/2026.
- MKT Esportivo. "Cupom Mercado Livre liberado hoje tem 10% com até 200 de desconto (19/11)", 19/11/2026. <https://www.mktesportivo.com/2026/11/cupom-mercado-livre-liberado-hoje-tem-10-com-ate-200-de-desconto-19-11/>. Acesso em 02/12/2026.
- Seletronic. "Cupom Mercado Livre hoje libera 20% OFF sem valor mínimo em lista especial no Esquenta Black Friday", 20/11/2026. <https://seletronic.com.br/mercado-livre-cupom-desconto-20-off-sem-minimo-lista-especial-esquenta-black-friday/>. Acesso em 02/12/2026.
- Seletronic. Novos cupons de R$ 200 OFF em tecnologia e 15% OFF em casa, 21/11/2026. <https://seletronic.com.br/mercado-livre-novos-cupons-200-off-tecnologia-15-off-casa-black-friday/>. Acesso em 25/11/2026.
- Seletronic. Novos cupons de até R$ 230 OFF em todo o site, 22/11/2026. <https://seletronic.com.br/mercado-livre-novos-cupons-ate-230-off-todo-site-black-friday/>. Acesso em 25/11/2026.
- MKT Esportivo. Cupom de 10% OFF disponível em 23/11, 23/11/2026. <https://www.mktesportivo.com/2026/11/cupom-mercado-livre-hoje-23-11-ate-100-reais-de-desconto-com-o-cupom-10-off/>. Acesso em 25/11/2026.
- MKT Esportivo. "Cupom Mercado Livre hoje (24/11): 10% de desconto com até 200 reais liberados", 24/11/2026. <https://www.mktesportivo.com/2026/11/cupom-mercado-livre-hoje-24-11-10-de-desconto-com-ate-200-reais-liberados/>. Acesso em 25/11/2026.
- MKT Esportivo. Seis códigos no esquenta Black Friday, 25/11/2026. <https://www.mktesportivo.com/2026/11/cupom-mercado-livre-hoje-25-11-6-codigos-libertados-no-esquenta-black-friday/>. Acesso em 25/11/2026.
- As demais fontes do calendário (contexto da temporada e 26–28/11) estão em [`ameacas.md`, §2](ameacas.md#2-calendário-promocional-do-mercado-livre-durante-a-coleta).
