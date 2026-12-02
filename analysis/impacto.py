"""Estimativa de impacto para quem usa o site (issue #32, C-8).

Traduz os resultados em números do mundo real (design §5.11):

- Espera: diferença de LCP entre o perfil móvel e o desktop × visitas
  mensais do Brasil × parcela móvel = horas de espera por mês.
- Acessibilidade: auditorias reprovadas por tipo de página, ligadas ao tipo
  de deficiência afetado, e visitas potencialmente expostas = visitas ×
  prevalência (IBGE, PNAD Contínua 2022).

As entradas externas vêm de docs/impacto-fontes.md (#28), com link e data de
acesso lá. Não há número de usuários únicos do ML no Brasil, então a
exposição é contada em visitas, e não em pessoas.

Uso (na raiz do repositório):
    python analysis/impacto.py

Saídas em analysis/out/impacto/: auditorias_por_tipo.csv, espera.csv,
exposicao.csv e relatorio.md.
"""

from __future__ import annotations

import sys
from pathlib import Path

import pandas as pd

RAIZ = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RAIZ))
from analysis.stats import filtro_minimo  # noqa: E402

DATASET = RAIZ / "data" / "processed" / "dataset.csv"
DIR_SAIDA = RAIZ / "analysis" / "out" / "impacto"

# --- Entradas externas (docs/impacto-fontes.md, acesso em 02/12/2026) -------
# Visitas mensais ao site vindas do Brasil: valor central ≈ 280 mi
# (Similarweb out./2026: 283,8 mi × 98,31%; Conversion dez./2025: 280,5 mi);
# alternativa 175,6 mi (Semrush, out./2026).
VISITAS = {"central": 280e6, "baixo": 175.6e6}
# Parcela móvel das visitas web: ≈ 61% (setor Marketplace, Conversion,
# dez./2025, derivado); alternativa 20% (Semrush, só ML, out./2026).
PARCELA_MOVEL = {"central": 0.61, "baixo": 0.20}
# Prevalência de deficiência, população de 2 anos ou mais (IBGE, PNAD 2022).
PREVALENCIA = {
    "visual": 0.031,
    "motora_membros_superiores": 0.023,  # levantar uma garrafa de 2 L (a maior das duas)
    "mental_intelectual": 0.026,
    "qualquer_deficiencia": 0.089,
}

# --- Ligação auditoria → quem é afetado (feita pelo grupo, não pelo IBGE) ----
AFETADOS = {
    "color-contrast": ("baixa visão", "visual"),
    "target-size": ("dificuldade motora nos membros superiores (alvos de toque pequenos)", "motora_membros_superiores"),
    "link-name": ("usuários de leitor de tela (links sem nome)", "visual"),
    "label-content-name-mismatch": ("usuários de leitor de tela e de comando de voz", "visual"),
    "aria-prohibited-attr": ("usuários de leitor de tela", "visual"),
    "heading-order": ("usuários de leitor de tela; dificuldade de concentração ou compreensão (estrutura)", "visual"),
    "label": ("usuários de leitor de tela; dificuldade de compreensão (campos sem rótulo)", "visual"),
    "link-in-text-block": ("baixa visão e daltonismo (link distinguido só pela cor)", "visual"),
}
TIPOS = ["categoria", "busca", "produto"]


def carregar() -> pd.DataFrame:
    return filtro_minimo(pd.read_csv(DATASET)).reset_index(drop=True)


def auditorias_por_tipo(df: pd.DataFrame) -> pd.DataFrame:
    """Nº de URLs (de 6) de cada tipo com a auditoria reprovada no perfil móvel."""
    movel = df[(df["strategy"] == "mobile") & (df["tipo"].isin(TIPOS))].copy()
    movel["auditoria"] = movel["a11y_reprovadas_ids"].fillna("").str.split(";")
    longo = movel.explode("auditoria")
    longo = longo[longo["auditoria"] != ""]
    tab = longo.groupby(["auditoria", "tipo"])["slot_id"].nunique().unstack(fill_value=0)
    tab = tab.reindex(columns=TIPOS, fill_value=0)
    tab["total_urls"] = tab.sum(axis=1)
    tab["quem_e_afetado"] = [AFETADOS.get(a, ("—", None))[0] for a in tab.index]
    return tab.sort_values("total_urls", ascending=False).reset_index()


def espera(df: pd.DataFrame) -> pd.DataFrame:
    """Horas de espera a mais por mês no perfil móvel, nos dois cenários."""
    base = df[df["tipo"].isin(TIPOS)]
    lcp_movel = base.loc[base["strategy"] == "mobile", "lcp_ms"].median()
    lcp_desktop = base.loc[base["strategy"] == "desktop", "lcp_ms"].median()
    delta_s = (lcp_movel - lcp_desktop) / 1000
    linhas = []
    for cenario in ("central", "baixo"):
        visitas_movel = VISITAS[cenario] * PARCELA_MOVEL[cenario]
        linhas.append({
            "cenario": cenario,
            "lcp_movel_ms": lcp_movel,
            "lcp_desktop_ms": lcp_desktop,
            "delta_s": delta_s,
            "visitas_mes": VISITAS[cenario],
            "parcela_movel": PARCELA_MOVEL[cenario],
            "visitas_moveis_mes": visitas_movel,
            "horas_mes": delta_s * visitas_movel / 3600,
        })
    return pd.DataFrame(linhas)


def crux_acima_limiar(df: pd.DataFrame) -> tuple[int, int, float]:
    """URLs cujo p75 de LCP do CrUX (usuários reais, móvel) passa de 2,5 s."""
    movel = df[(df["strategy"] == "mobile") & (df["tipo"].isin(TIPOS))]
    p75 = movel.groupby("slot_id")["crux_lcp_p75_ms"].median().dropna()
    return int((p75 > 2500).sum()), len(p75), float(p75.median())


def exposicao() -> pd.DataFrame:
    """Visitas mensais potencialmente expostas, por grupo, nos dois cenários de audiência."""
    linhas = []
    for grupo, prev in PREVALENCIA.items():
        linhas.append({
            "grupo": grupo,
            "prevalencia": prev,
            "visitas_mes_central": VISITAS["central"] * prev,
            "visitas_mes_baixo": VISITAS["baixo"] * prev,
        })
    return pd.DataFrame(linhas)


def _mil(x: float) -> str:
    return f"{x / 1e3:,.0f}".replace(",", ".")


def _dec(x: float) -> str:
    return f"{x:.2f}".replace(".", ",")


def _mi(x: float) -> str:
    return f"{x / 1e6:,.1f}".replace(",", "X").replace(".", ",").replace("X", ".")


def relatorio(aud: pd.DataFrame, esp: pd.DataFrame, crux: tuple, exp: pd.DataFrame) -> str:
    c, b = esp.iloc[0], esp.iloc[1]
    linhas_aud = "\n".join(
        f"| `{r.auditoria}` | {r.categoria} | {r.busca} | {r.produto} | {r.quem_e_afetado} |"
        for r in aud.itertuples()
    )
    nomes = {"visual": "Visual (3,1%)", "motora_membros_superiores": "Motora, membros superiores (2,3%)",
             "mental_intelectual": "Mental/intelectual (2,6%)", "qualquer_deficiencia": "Qualquer deficiência (8,9%)"}
    linhas_exp = "\n".join(
        f"| {nomes[r.grupo]} | {_mi(r.visitas_mes_central)} mi | {_mi(r.visitas_mes_baixo)} mi |"
        for r in exp.itertuples()
    )
    return f"""# Estimativa de impacto (#C-8)

Gerado por `analysis/impacto.py` a partir de `data/processed/dataset.csv` e das entradas de `docs/impacto-fontes.md` (acesso em 02/12/2026).

## Espera no perfil móvel

Fórmula: **horas/mês = Δ × visitas do Brasil por mês × parcela móvel ÷ 3.600**, com Δ = mediana do LCP no perfil móvel − mediana no desktop (categoria, busca e produto).

| Cenário | Δ por carregamento | Visitas/mês | Parcela móvel | Visitas móveis/mês | Horas/mês |
|---|---|---|---|---|---|
| Central | {_dec(c.delta_s)} s ({_mil(c.lcp_movel_ms * 1e3)} − {_mil(c.lcp_desktop_ms * 1e3)} ms) | {_mi(c.visitas_mes)} mi | {c.parcela_movel:.0%} | {_mi(c.visitas_moveis_mes)} mi | **{_mil(c.horas_mes)} mil** |
| Baixo | {_dec(b.delta_s)} s | {_mi(b.visitas_mes)} mi | {b.parcela_movel:.0%} | {_mi(b.visitas_moveis_mes)} mi | **{_mil(b.horas_mes)} mil** |

Conta 1 carregamento por visita (limite inferior). Dados de campo (CrUX, móvel): o p75 do LCP passa de 2,5 s em {crux[0]} de {crux[1]} URLs (mediana dos p75: {_mil(crux[2] * 1e3)} ms).

## Auditorias reprovadas por tipo (perfil móvel)

Nº de URLs, de 6 por tipo, em que a auditoria foi reprovada em pelo menos uma execução.

| Auditoria | Categoria | Busca | Produto | Quem é afetado |
|---|---|---|---|---|
{linhas_aud}

## Visitas potencialmente expostas

Fórmula: **visitas/mês × prevalência** (IBGE, PNAD Contínua 2022, população de 2 anos ou mais).

| Grupo | Cenário central (280 mi) | Cenário baixo (175,6 mi) |
|---|---|---|
{linhas_exp}
"""


def main() -> None:
    df = carregar()
    aud = auditorias_por_tipo(df)
    esp = espera(df)
    crux = crux_acima_limiar(df)
    exp = exposicao()
    DIR_SAIDA.mkdir(parents=True, exist_ok=True)
    aud.to_csv(DIR_SAIDA / "auditorias_por_tipo.csv", index=False)
    esp.to_csv(DIR_SAIDA / "espera.csv", index=False)
    exp.to_csv(DIR_SAIDA / "exposicao.csv", index=False)
    (DIR_SAIDA / "relatorio.md").write_text(relatorio(aud, esp, crux, exp), encoding="utf-8")
    print(f"Saídas em {DIR_SAIDA}")


if __name__ == "__main__":
    main()
