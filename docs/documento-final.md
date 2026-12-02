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
| **Natureza** | Aplicada | Gera conhecimento sobre um software em produção, para quem usa e para quem mantém o site. Não busca teoria geral sobre desempenho web | Os resultados são diretamente acionáveis pelo ML: as páginas de categoria têm **2** auditorias de acessibilidade reprovadas, contra **4** na busca e **4** no produto no móvel (H4: ε² = 0,75, p de Holm = 0,005), e **nenhuma** medição móvel cumpre LCP ≤ 2,5 s (SLI = 0% em todos os tipos e horários) ([`tabela_hipoteses.csv`](../analysis/out/tabela_hipoteses.csv), [`relatorio.md`](../analysis/out/relatorio.md), [`sli_lcp.csv`](../analysis/out/sli_lcp.csv)) | Nada mudou. Os resultados confirmam o caráter aplicado: o que o estudo produz são diagnósticos de um sistema específico |
| **Objetivos** | Descritiva, com componente explicativo restrito a dois fatores | Descritiva porque caracteriza desempenho e acessibilidade por tipo, perfil e horário (Q1–Q4). O componente explicativo ficou restrito: só o **perfil** explica o LCP (H1) e só o **tipo de página** explica as reprovadas (H4). Tipo × LCP (H2) e horário × TTFB (H3) não explicaram a variação. "Explicativo" aqui é associação entre fator e métrica, não causa: o LCP em dois níveis das categorias foi descrito, mas a causa não foi investigada | H1: razão móvel/desktop = 3,58 (IC 3,44–3,72); H4: ε² = 0,75; H2: p = 0,529; H3: razão 1,047 (IC 0,971–1,128), p = 0,233 ([`tabela_hipoteses.csv`](../analysis/out/tabela_hipoteses.csv)) | **Mudou.** A v1 dizia "descritiva e explicativa", supondo que tipo, perfil e horário explicariam a variação (H1–H4). Com 2 de 4 hipóteses sem rejeição, o estudo é sobretudo descritivo, e o lado explicativo vale só para perfil (LCP) e tipo (acessibilidade) |
| **Abordagem** | Quantitativa | Todas as métricas são numéricas (ms, contagens, categorias do CrUX), e a análise usa estatística descritiva, testes de hipótese e tamanho de efeito. Não houve dado qualitativo (entrevista, observação) | 873 medições de 23 execuções; 5 testes com Holm, razões com IC, ε² e Cliff's delta com IC por bootstrap, kappa ([`relatorio.md`](../analysis/out/relatorio.md), [`cliffs_delta.csv`](../analysis/out/cliffs_delta.csv)) | Nada mudou. Os resultados não trouxeram nada que pedisse um componente qualitativo dentro do escopo coletado |
| **Procedimentos** | Quase-experimento de campo, com análise de dados de operação (CrUX) | O grupo escolhe os fatores e níveis (perfil, horário, tipo), mas os objetos (URLs) são escolhidos por critério, sem randomização, e o sistema não é controlado. O CrUX traz dados de operação de usuários reais. Com os resultados, o CrUX passou a ter outro papel: em vez de complemento, ele é a **verificação do instrumento sintético** | H5: o LCP sintético móvel fica em média **1.964 ms** acima do p75 do CrUX, com Spearman ρ = 0,046 e kappa = −0,095 (Wilcoxon p < 0,001). O fator manipulado (perfil) tem o maior efeito do estudo: Cliff's delta = 1,00, todas as 18 URLs mais lentas no móvel ([`tabela_hipoteses.csv`](../analysis/out/tabela_hipoteses.csv), [`cliffs_delta.csv`](../analysis/out/cliffs_delta.csv)) | A classificação não mudou. A justificativa mudou: a análise de dados de operação deixou de ser só triangulação e mostrou que os valores absolutos do instrumento sintético não representam o usuário real |
| **Tempo** | Longitudinal curto (medidas repetidas por 7 dias), com painel desbalanceado | Medidas repetidas da mesma amostra de URLs ao longo da semana de 18/11 a 25/11/2026, duas vezes no pico e duas na madrugada. A dimensão temporal é usada no modelo como efeito aleatório de dia, mas a semana é curta demais para falar em tendência | 23 de 28 execuções previstas (10 de pico e 13 de madrugada), com dados de 19/11 a 25/11 e pico só de 20/11 a 24/11 ([`relatorio.md`](../analysis/out/relatorio.md), [`anomalias.md`](anomalias.md)). Sinal indireto de variação entre dias: a mediana do peso das páginas móveis subiu para 2.129 e 2.138 KiB em 24–25/11 ([`anomalias.md`](anomalias.md#campanhas-e-banners-em-2425112026-b-6)) | A classificação não mudou. A v1 previa "4 vezes por dia durante 7 dias"; a final registra o desbalanceamento real (23 de 28 execuções) e que pico e madrugada não cobrem os mesmos dias |
| **Controle** | Parcial | O grupo controla as URLs, os horários, o perfil, a ordem das chamadas (sorteada) e a versão do instrumento registrada. Não controla o ML (deploys, campanhas), a infraestrutura da PSI nem o agendador do GitHub | O que o grupo controlava ficou estável: Lighthouse 13.6.0 em todas as linhas, nenhuma URL reserva, 1 linha excluída em 874 ([`relatorio.md`](../analysis/out/relatorio.md), [`anomalias.md`](anomalias.md#validação-da-coleta-principal-scriptsvalidatepy-b-7)). O que não controlava falhou ou variou: o `schedule` do GitHub perdeu 5 execuções, e havia campanha do esquenta em todos os 8 dias da coleta ([`ameacas.md`](ameacas.md#2-calendário-promocional-do-mercado-livre-durante-a-coleta)) | A classificação não mudou. A justificativa ganhou o agendador como fator não controlado, que a v1 não previa |
| **Nível de evidência** | Moderado no conjunto, mas diferente por hipótese: **forte** para H1 e H4, **moderado** para o nulo de H3, **fraco (inconclusivo)** para H2; os valores absolutos de LCP têm evidência fraca como retrato do usuário (H5) | Ganha força com o desenho fatorial, as repetições, os testes fixados a priori, a correção de Holm e a triangulação com o CrUX. Perde com a falta de randomização, a semana atípica, a medição sintética e as 6 URLs por tipo | H1: IC 3,44–3,72 e Cliff's delta 1,00; H4: ε² = 0,75 (IC 0,73–0,91), igual no desktop (p = 0,001); H3: IC 0,971–1,128, que exclui uma piora maior que 13% no pico; H2: ε² = 0,075 com IC de 0,006 a 0,651, e o desktop dá o resultado oposto (p = 0,011) ([`tabela_hipoteses.csv`](../analysis/out/tabela_hipoteses.csv), [`sensibilidade_desktop.csv`](../analysis/out/sensibilidade_desktop.csv)); H5: kappa = −0,095 | **Mudou.** A v1 dava um "moderado" único. A final gradua por hipótese, porque os resultados mostraram efeitos muito nítidos (H1, H4), um nulo informativo (H3) e um resultado inconclusivo que depende do perfil (H2) |

**Pendência mantida:** os slides da Aula 8 não estão no repositório. As categorias seguem os nomes do enunciado; um integrante humano deve conferir se as opções de cada categoria (por exemplo, "quase-experimento" e "longitudinal") batem com a nomenclatura da aula.

## 5. Resultados

> _Pendente: #29 (B-10) — descritiva, testes de hipótese e tamanho de efeito, a partir de `analysis/out/`._

## 6. Reaproveitamento dos Labs 01–04

> _Pendente: #29 (B-10) — tabela do que foi reaproveitado de cada laboratório (design §5.12)._

## 7. Ameaças à validade

> _Pendente: #26 (A-10) — ameaças finais dos 4 tipos, com mitigação, e calendário promocional da coleta._

## 8. Limitações

> _Pendente: #27 (A-11) — limitações do estudo e o que não é possível afirmar._

## 9. O que o estudo mostrou?

> _Pendente: #27 (A-11) — conclusão: o que o estudo mostrou._

## 10. O que isso significa para quem usa?

> _Pendente: #32 (C-8) — estimativa de impacto em números do mundo real e o que não é possível afirmar._

## Referências

> _Cada issue acrescenta aqui as referências que citar._
