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

> _Pendente: #27 (A-11) — pergunta de pesquisa e caminho escolhido para respondê-la._

## 3. Método

> _Pendente: #27 (A-11) — desenho, GQM, entidades/atributos/escalas, hipóteses e ética._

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

> _Pendente: #27 (A-11) — limitações do estudo e o que não é possível afirmar._

## 9. O que o estudo mostrou?

> _Pendente: #27 (A-11) — conclusão: o que o estudo mostrou._

## 10. O que isso significa para quem usa?

> _Pendente: #32 (C-8) — estimativa de impacto em números do mundo real e o que não é possível afirmar._

## Referências

> _Cada issue acrescenta aqui as referências que citar._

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
