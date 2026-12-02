# Fontes de impacto (#28, `#B-9`)

Números públicos, com link e data de acesso, que a estimativa de impacto (#32, `#C-8`, [design §5.11](superpowers/specs/2026-11-16-mercadolivre-desempenho-acessibilidade-design.md#511-impacto-e-o-que-não-é-possível-afirmar)) usa. Este arquivo **não** faz a estimativa: só reúne as entradas e diz quão boa é cada uma.

**Regras seguidas**

- Cada número foi copiado da fonte indicada, na data de acesso indicada. Os poucos valores **derivados** (uma conta simples sobre números da fonte) estão marcados como "derivado", com a conta ao lado.
- Nenhuma página do Mercado Livre foi aberta para montar este arquivo. Os três hosts do ML proíbem agentes de IA no `robots.txt` ([`etica.md`, §5](etica.md#5-achado-bloqueio-a-claudebot-e-claude-user)); as fontes abaixo são de terceiros (Similarweb, Semrush, Conversion) e do IBGE.
- "mi" = milhões. Datas no formato dd/mm/aaaa.

## 1. Audiência mensal do ML no Brasil

| Fonte | Período | Número | Recorte Brasil | Link | Acesso |
|---|---|---|---|---|---|
| Similarweb (estimativa de painel) | outubro de 2026 | **283,8 mi de visitas** ao domínio `mercadolivre.com.br`, "worldwide" | O Brasil é o 1º país de origem do tráfego; a tabela de países mostra "Brazil … 98,31%". O texto extraído junta duas colunas, então o 98,31% é lido como a fatia do Brasil, mas isso não foi confirmado na interface | <https://www.similarweb.com/website/mercadolivre.com.br/> | 02/12/2026 |
| Semrush (estimativa de painel) | outubro de 2026 (página "Last updated: November 11, 2026") | **185,32 mi de visitas** (set.: 190,03 mi; ago.: 209,42 mi) | **Brasil: 94,78%, 175,64 mi de visitas** | <https://www.semrush.com/website/mercadolivre.com.br/overview/> | 02/12/2026 |
| Conversion, *Relatório Setores do E-commerce no Brasil* (dados do Similarweb), última edição | dezembro de 2025 | **416,1 mi de visitas** do ML (web + app Android), só acessos do Brasil; 1º do ranking, com 16% da audiência do e-commerce brasileiro. Destas, **135,6 mi** são do app Android | Já é só Brasil | <https://www.conversion.com.br/wp-content/uploads/2026/01/Janeiro-26-Relatorio-Setores-do-E-commerce-no-Brasil.pdf> (p. 8 e 13) | 02/12/2026 |
| Conversion (derivado) | dezembro de 2025 | **≈ 280,5 mi de visitas web** (416,1 − 135,6) | Brasil | idem | 02/12/2026 |

**Leitura.** As fontes não concordam no valor: para o site (web), o Similarweb dá ≈ 279 mi de visitas do Brasil em out./2026 (283,8 × 98,31%, derivado) e a Conversion, também a partir do Similarweb, ≈ 280,5 mi em dez./2025; o Semrush dá 175,6 mi em out./2026. A faixa honesta para o site é **de ≈ 175 a ≈ 280 mi de visitas por mês vindas do Brasil**. São **visitas**, e não pessoas: uma pessoa faz várias visitas por mês.

**Não encontrado:** o número de **usuários únicos** (pessoas) do site no Brasil. O MercadoLibre publica compradores únicos só para a América Latina (≈ 94 mi no 3T26) e não por país ([`evidencias.md`](evidencias.md)), e o relatório de RI não traz a proporção do Brasil nesse número. A única proporção do Brasil em valor absoluto no RI é a da **receita** (US$ 6.001 mi de US$ 10.750 mi no 3T26, cerca de 56%), que não deve ser usada para recortar compradores ou visitas. **Limitação declarada:** a estimativa de impacto deve partir de visitas, e não de pessoas.

## 2. Parcela de acessos móveis

| Fonte | Período | Número | Link | Acesso |
|---|---|---|---|---|
| Conversion, setor **Marketplace** (não só o ML) | dezembro de 2025 | **42,3% mobile web, 27,3% desktop e 30,4% app** (Android) das visitas do setor no Brasil | <https://www.conversion.com.br/wp-content/uploads/2026/01/Janeiro-26-Relatorio-Setores-do-E-commerce-no-Brasil.pdf> (p. 17) | 02/12/2026 |
| Conversion (derivado), setor Marketplace, **só web** | dezembro de 2025 | **≈ 60,8% das visitas web vêm do celular** (42,3 ÷ (42,3 + 27,3)) | idem | 02/12/2026 |
| Conversion, total do e-commerce brasileiro | dezembro de 2025 | 51,3% mobile web, 23,2% desktop, 25,4% app; "mais de 77% dos acessos a e-commerce foram feitos a partir de celular" | idem (p. 17) | 02/12/2026 |
| Semrush, `mercadolivre.com.br`, tráfego do Brasil | outubro de 2026 | 79,59% desktop e **20,41% mobile** | <https://www.semrush.com/website/mercadolivre.com.br/overview/> | 02/12/2026 |
| Similarweb, `mercadolivre.com.br` | outubro de 2026 | **Não publicado** na página gratuita (só "All traffic") | <https://www.similarweb.com/website/mercadolivre.com.br/> | 02/12/2026 |
| Statista, "mobile share traffic Mercado Libre by country" | — | **Não lido** (HTTP 403) | <https://www.statista.com/statistics/1295746/mobile-share-traffic-mercado-libre-country/> | 02/12/2026 |

**Leitura.** Não há fonte pública com a parcela móvel do **próprio** `mercadolivre.com.br`. A melhor aproximação é a do setor Marketplace (Conversion, base Similarweb): cerca de **61% das visitas web** são de celular. O Semrush dá 20%, um valor muito diferente e pouco plausível para o e-commerce brasileiro, mas que fica registrado. Recomendação para a #32: usar 61% como valor central e mostrar a conta também com 20%, para deixar a sensibilidade visível. O app nativo (30,4% do setor) fica **fora** do estudo, que mede só o site ([§8.3](documento-final.md#83-o-que-não-é-possível-afirmar-a-partir-dos-resultados)).

## 3. Pessoas com deficiência no Brasil, por tipo (IBGE, PNAD Contínua 2022)

Fonte: IBGE. *Pessoas com deficiência 2022*. PNAD Contínua, informativo, 2023 (ISBN 978-85-240-4573-8), p. 3–4. <https://biblioteca.ibge.gov.br/visualizacao/livros/liv102013_informativo.pdf>. Acesso em 02/12/2026.

O IBGE considera pessoa com deficiência quem declarou ter **muita dificuldade** ou **não conseguir de modo algum** realizar ao menos uma das atividades (questionário do Grupo de Washington), entre pessoas de 2 anos ou mais. Os percentuais são sobre **toda a população de 2 anos ou mais**, e não sobre as pessoas com deficiência, e uma pessoa pode estar em mais de uma linha.

| Domínio (texto do IBGE) | % da população de 2 anos ou mais | Barreira do estudo que mais se relaciona |
|---|---|---|
| **Total com alguma deficiência** | **8,9% (18,6 mi de pessoas)** | — |
| Visual: dificuldade para enxergar, mesmo usando óculos ou lentes de contato | **3,1%** | contraste, texto alternativo de imagens, nomes de links e botões para leitor de tela |
| Auditiva: dificuldade para ouvir, mesmo usando aparelhos auditivos | **1,2%** | legendas de vídeo (pouco presente nas páginas medidas) |
| Motora (membros inferiores): andar ou subir degraus | 3,4% | pouca relação direta com o site |
| Motora (membros superiores): levantar uma garrafa de 2 L da cintura até os olhos | 2,3% | alvos de toque pequenos, navegação por teclado |
| Motora (membros superiores): pegar objetos pequenos ou abrir e fechar recipientes | 1,4% | alvos de toque pequenos, navegação por teclado |
| Mental/intelectual: aprender, lembrar-se das coisas ou se concentrar | **2,6%** | rótulos de formulário, estrutura de títulos, linguagem |
| Autocuidado: tomar banho, calçar-se, pentear-se, escovar os dentes ou vestir-se | 1,2% | — |
| Comunicação: compreender e ser compreendido | 1,1% | linguagem, estrutura do conteúdo |
| Deficiência em uma só função | 5,5% | — |
| Deficiência em duas ou mais funções | 3,4% | — |

Derivado: população de 2 anos ou mais ≈ **209 mi** (18,6 mi ÷ 8,9%).

**Cuidados no uso.**

- O IBGE avisa que os números da PNAD Contínua não são comparáveis aos do Censo 2022 (14,4 mi de pessoas com deficiência), por diferenças de método. Este estudo usa só a PNAD, como pede o design.
- A coluna "barreira que mais se relaciona" é uma ligação feita pelo grupo, e não do IBGE. As auditorias reprovadas que o estudo contou ainda não foram listadas por tipo de página (sugestão não executada, [§8.2](documento-final.md#82-outras-limitações)), então a #32 só pode falar em pessoas **potencialmente** expostas a barreiras automáticas, e não em pessoas afetadas.
- A prevalência é da população, e não de quem usa internet ou o ML. O informativo não traz o uso de internet por pessoas com deficiência; aplicar 8,9% às visitas supõe que a deficiência é tão comum entre os visitantes quanto na população, e isso precisa ser declarado.

## 4. Medição de concorrentes (opcional)

**Não feita.** O checklist a deixava opcional, e ela exigiria novas chamadas à PSI fora da coleta e do desenho fixado. O estudo compara só o ML, variando fatores ([§2](documento-final.md#2-pergunta-de-pesquisa-e-caminho)), e não se compara a concorrentes.

## 5. Resumo para a #32

| Entrada | Valor central | Faixa ou alternativa | Qualidade |
|---|---|---|---|
| Visitas mensais ao site vindas do Brasil | ≈ 280 mi (Similarweb, out./2026; Conversion, dez./2025) | 175,6 mi (Semrush, out./2026) | estimativa de painel de terceiros; visitas, não pessoas |
| Parcela móvel das visitas web | ≈ 61% (setor Marketplace, dez./2025) | 20% (Semrush, só ML) | aproximação do setor; não há dado público do próprio ML |
| Pessoas com deficiência, 2 anos ou mais | 8,9% (18,6 mi) | por tipo: visual 3,1%, mental/intelectual 2,6%, auditiva 1,2% | dado oficial (IBGE), mas da população, não dos visitantes |
| Usuários únicos do ML no Brasil | **não encontrado** | compradores únicos da América Latina: ≈ 94 mi (3T26) | sem recorte por país |
