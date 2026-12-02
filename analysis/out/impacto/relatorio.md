# Estimativa de impacto (#C-8)

Gerado por `analysis/impacto.py` a partir de `data/processed/dataset.csv` e das entradas de `docs/impacto-fontes.md` (acesso em 02/12/2026).

## Espera no perfil móvel

Fórmula: **horas/mês = Δ × visitas do Brasil por mês × parcela móvel ÷ 3.600**, com Δ = mediana do LCP no perfil móvel − mediana no desktop (categoria, busca e produto).

| Cenário | Δ por carregamento | Visitas/mês | Parcela móvel | Visitas móveis/mês | Horas/mês |
|---|---|---|---|---|---|
| Central | 3,08 s (4.385 − 1.302 ms) | 280,0 mi | 61% | 170,8 mi | **146 mil** |
| Baixo | 3,08 s | 175,6 mi | 20% | 35,1 mi | **30 mil** |

Conta 1 carregamento por visita (limite inferior). Dados de campo (CrUX, móvel): o p75 do LCP passa de 2,5 s em 9 de 18 URLs (mediana dos p75: 2.468 ms).

## Auditorias reprovadas por tipo (perfil móvel)

Nº de URLs, de 6 por tipo, em que a auditoria foi reprovada em pelo menos uma execução.

| Auditoria | Categoria | Busca | Produto | Quem é afetado |
|---|---|---|---|---|
| `color-contrast` | 6 | 6 | 6 | baixa visão |
| `target-size` | 6 | 6 | 6 | dificuldade motora nos membros superiores (alvos de toque pequenos) |
| `link-name` | 0 | 3 | 6 | usuários de leitor de tela (links sem nome) |
| `label-content-name-mismatch` | 0 | 3 | 4 | usuários de leitor de tela e de comando de voz |
| `heading-order` | 0 | 6 | 0 | usuários de leitor de tela; dificuldade de concentração ou compreensão (estrutura) |
| `aria-prohibited-attr` | 0 | 5 | 0 | usuários de leitor de tela |
| `label` | 0 | 0 | 2 | usuários de leitor de tela; dificuldade de compreensão (campos sem rótulo) |
| `link-in-text-block` | 1 | 0 | 1 | baixa visão e daltonismo (link distinguido só pela cor) |

## Visitas potencialmente expostas

Fórmula: **visitas/mês × prevalência** (IBGE, PNAD Contínua 2022, população de 2 anos ou mais).

| Grupo | Cenário central (280 mi) | Cenário baixo (175,6 mi) |
|---|---|---|
| Visual (3,1%) | 8,7 mi | 5,4 mi |
| Motora, membros superiores (2,3%) | 6,4 mi | 4,0 mi |
| Mental/intelectual (2,6%) | 7,3 mi | 4,6 mi |
| Qualquer deficiência (8,9%) | 24,9 mi | 15,6 mi |
