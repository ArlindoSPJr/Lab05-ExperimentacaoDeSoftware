"""Dashboard de apresentação do Lab05: desempenho e acessibilidade do Mercado Livre.

Rodar a partir da raiz do repositório:

    streamlit run dashboard/app.py

O dashboard só LÊ os resultados já gerados (data/processed/dataset.csv e
analysis/out/**). Nenhuma estatística é recalculada aqui, exceto agregações
simples (medianas por URL, mediana por execução) para desenhar os gráficos.

Feito para projeção: página inteira, fontes grandes, indicadores e cartões em
grade (mesma altura e largura) e gráficos que acompanham a largura da tela.

Escolha de gráfico por resultado (guia "Análise de Dados Aplicada à
Experimentação em ES", Grupo 1):
- proporção com KPI no centro (execuções realizadas)  -> donut (p. 53)
- hierarquia objetivo -> perguntas -> métricas (GQM)   -> organograma (p. 63)
- fluxo da coleta                                     -> fluxograma (p. 67)
- poder × efeito                                      -> linhas (p. 31)
- comparar categorias (SLI, horas, visitas)           -> barras / agrupadas (p. 25, 27)
- distribuição bimodal do LCP                         -> violino (p. 41)
- estabilidade ao longo das execuções (TTFB)          -> control chart (p. 86)
- matriz auditoria × tipo                             -> heatmap (p. 49)
- priorizar auditorias                                -> barras ordenadas, estilo Pareto (p. 78)
- relação sintético × campo                           -> dispersão (p. 45)
"""

from __future__ import annotations

from pathlib import Path

import altair as alt
import pandas as pd
import streamlit as st

RAIZ = Path(__file__).resolve().parent.parent
OUT = RAIZ / "analysis" / "out"

# --- Paleta (validada com o validador de paleta do skill dataviz, fundo claro) ---
TIPO_CORES = {"categoria": "#2a78d6", "busca": "#eb6834", "produto": "#1baf7a"}
PERFIL_CORES = {"desktop": "#008300", "móvel": "#6250d6"}
JANELA_CORES = {"madrugada": "#2a78d6", "pico": "#eb6834"}
VERMELHO = "#e34948"  # reservado para limiar / falha
CINZA = "#8a8984"
TINTA = "#0b0b0b"
TINTA_2 = "#3f3e3b"

# Tamanhos de fonte dos gráficos (px), pensados para projeção
F_EIXO = 19
F_TITULO_EIXO = 20
F_ROTULO = 22

GRADIENTES = [
    "linear-gradient(135deg,#8e2de2,#4a00e0)",  # roxo
    "linear-gradient(135deg,#5bbf2a,#2f8a00)",  # verde
    "linear-gradient(135deg,#ec3b50,#b3122e)",  # vermelho
    "linear-gradient(135deg,#f9a01b,#e65c00)",  # laranja
    "linear-gradient(135deg,#2f9cf5,#1f4fd6)",  # azul
]

UM = pd.DataFrame({"_": [0]})  # uma linha, para réguas e rótulos com alt.datum

st.set_page_config(page_title="Mercado Livre · Lab05", page_icon="📊", layout="wide")

st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Poppins:wght@400;500;600;700;800&display=swap');
    html {font-size: clamp(14px, 1.85vh, 22px);}
    html, body, p, h1, h2, h3, h4, li, td, th, label, .stMarkdown div {font-family: 'Poppins', sans-serif !important;}
    [data-testid="stAppViewContainer"], [data-testid="stMain"] {background: #f4f5fa;}
    header[data-testid="stHeader"] {background: transparent;}
    [data-testid="stToolbar"] {display: none;}
    .block-container {max-width: 100% !important; padding: 1.6rem 2rem 1rem 2rem;}
    h1 {font-size: 2.1rem !important; font-weight: 700 !important; color:#26243a !important; line-height: 1.15 !important; padding: .05rem 0 .6rem 0 !important;}
    p, li {font-size: 1.1rem;}

    /* menu lateral escuro */
    [data-testid="stSidebar"] {background: #2d2b3d; min-width: 310px !important;}
    [data-testid="stSidebar"] * {color: #e9e8f2;}
    [data-testid="stSidebarHeader"] button svg {fill:#e9e8f2;}
    .logo {display:flex; align-items:center; gap:.6rem; font-weight:700; font-size:1.25rem; letter-spacing:.04em; padding:.2rem .4rem 1.2rem .4rem; color:#fff;}
    .logo span.marca {width:2.1rem; height:2.1rem; border-radius:10px; background:linear-gradient(135deg,#ff5f9e,#8e2de2); display:inline-block;}
    [data-testid="stSidebar"] [role="radiogroup"] {gap: .25rem;}
    [data-testid="stSidebar"] [role="radiogroup"] label {width:100%; padding:.65rem .9rem; border-radius:10px; margin:0;}
    [data-testid="stSidebar"] [role="radiogroup"] label > span:first-child {display:none;}
    [data-testid="stSidebar"] [role="radiogroup"] label > div > div > div:first-child:not(:has(p)) {display:none;}
    [data-testid="stSidebar"] [role="radiogroup"] label p {white-space: nowrap;}
    [data-testid="stSidebar"] [role="radiogroup"] label p {font-size: 1.15rem !important; font-weight:500;}
    [data-testid="stSidebar"] [role="radiogroup"] label:hover {background:#3a3850;}
    [data-testid="stSidebar"] [role="radiogroup"] label:has(input:checked) {background:#46435f; box-shadow: inset 4px 0 0 #ff5f9e;}
    [data-testid="stSidebar"] [role="radiogroup"] label:has(input:checked) p {color:#fff; font-weight:700;}

    /* painéis brancos (gráficos) */
    div[data-testid="stVerticalBlock"]:has(> div[data-testid="stElementContainer"] .painel-t) {padding: 1rem 1.1rem .6rem 1.1rem;background:#fff; border:none !important; border-radius:14px; box-shadow:0 4px 18px rgba(40,36,80,.08);}
    .painel-t {font-size:1.35rem; font-weight:700; color:#26243a; margin:.2rem 0 0 0;}
    .painel-t2 {font-size:1.35rem; font-weight:700; color:#26243a; margin:.6rem 0 .3rem 0;}
    .painel-s {font-size:.9rem; color:#8a8aa0; margin:0 0 .2rem 0;}

    /* abas em pílula */
    [role="tablist"] {margin-bottom:.3rem; gap:.5rem; background:#fff; padding:.45rem; border-radius:14px; box-shadow:0 4px 18px rgba(40,36,80,.08); border:none !important;}
    [data-testid="stTab"] {border-radius:10px; padding:.45rem 1.1rem !important; border:none !important;}
    [data-testid="stTab"] p {font-size: 1.15rem !important; font-weight: 600; color:#4a4766;}
    [data-testid="stTab"][aria-selected="true"] {background:linear-gradient(135deg,#8e2de2,#4a00e0);}
    [data-testid="stTab"][aria-selected="true"] p {color:#fff !important;}
    .kicker {color:#8e2de2; font-weight:700; letter-spacing:.1em; text-transform:uppercase; font-size:.95rem;}
    .pergunta {font-size: 1.9rem; font-weight: 600; line-height: 1.4; color:#26243a; background:#fff; border-radius:14px; border-left: 10px solid #8e2de2; padding: 1rem 1.4rem; margin: .2rem 0 1.1rem 0; box-shadow:0 4px 18px rgba(40,36,80,.08);}
    .grade {display:grid; gap: 1rem; align-items: stretch; margin: .1rem 0 .8rem 0;}

    /* indicadores em degradê */
    .kpi {position:relative; overflow:hidden; border-radius: 14px; padding: .75rem 1.2rem; color:#fff; box-shadow:0 6px 20px rgba(40,36,80,.18);}
    .kpi::after {content:""; position:absolute; right:-2.2rem; bottom:-2.6rem; width:8rem; height:8rem; border-radius:50%; background:rgba(255,255,255,.14);}
    .kpi::before {content:""; position:absolute; right:2.2rem; top:-2.4rem; width:5rem; height:5rem; border-radius:50%; background:rgba(255,255,255,.10);}
    .kpi-l {font-size: 1rem; font-weight:600; opacity:.95;}
    .kpi-v {font-size: 2.3rem; font-weight: 800; line-height:1.15; margin:.25rem 0;}
    .kpi-s {font-size: .9rem; opacity:.92;}
    .badge-k {display:inline-block; position:relative; z-index:1; padding:.15rem .8rem; border-radius:999px; font-weight:700; background:#fff; font-size:.9rem; margin-top:.35rem;}

    /* cartões brancos */
    .card {background:#fff; border-radius: 14px; padding: 1rem 1.3rem; box-shadow:0 4px 18px rgba(40,36,80,.08); font-size: 1.2rem; line-height: 1.55; color:#26243a;}
    .card h3 {font-size: 1.6rem; font-weight:700; margin: 0 0 .5rem 0; padding: 0; color:#26243a;}
    .badge {display:inline-block; padding:.25rem .9rem; border-radius:999px; font-weight:600; color:#fff; font-size:.95rem; margin:.25rem .3rem 0 0;}
    .nota {color:#6b6a80; font-size: 1.05rem;}

    table.t7 {width:100%; border-collapse: separate; border-spacing:0; font-size: 1.35rem; background:#fff; border-radius:14px; overflow:hidden; box-shadow:0 4px 18px rgba(40,36,80,.08);}
    table.t7 th {text-align:left; background:linear-gradient(135deg,#8e2de2,#4a00e0); color:#fff; padding:.85rem 1.1rem; font-weight:600;}
    table.t7 td {padding:.95rem 1.1rem; border-bottom: 1px solid #ecebf3; color:#26243a;}
    table.t7 td:first-child {font-weight:700;}

    .caixa {border-radius: 14px; color:#fff; font-weight:700; text-align:center; display:flex; align-items:center; justify-content:center; padding:.8rem 1rem; line-height:1.3; box-shadow:0 6px 18px rgba(40,36,80,.15);}
    .caixa small {display:block; font-weight:500; font-size:.85em; opacity:.95;}
    .fluxo {display:grid; grid-template-columns: 1fr auto 1fr auto 1fr auto 1fr auto 1fr; gap:.6rem; align-items:center; margin:.6rem 0 1.4rem 0;}
    .fluxo .caixa {font-size:1.35rem; min-height:6.2rem;}
    .seta {font-size:2.2rem; color:#6b6a80; font-weight:800;}
    .pilha {display:grid; gap:.7rem;}
    .gqm {display:grid; grid-template-columns: repeat(5, 1fr); gap: .9rem; margin:.6rem 0 1.2rem 0;}
    .gqm .caixa {font-size:1.25rem; min-height:5.6rem;}
    .gqm .obj {grid-column: 1 / -1; background:linear-gradient(135deg,#2d2b3d,#4a4766); font-size:1.5rem; min-height:4.6rem;}
    .liga {text-align:center; color:#b9b8c8; font-size:1.6rem; line-height:.6; font-weight:800;}
    </style>
    """,
    unsafe_allow_html=True,
)


@alt.theme.register("lab05", enable=True)
def tema() -> alt.theme.ThemeConfig:
    return {
        "config": {
            "background": "transparent",
            "view": {"stroke": None},
            "font": "Poppins, Segoe UI, sans-serif",
            "axis": {
                "labelFontSize": F_EIXO,
                "titleFontSize": F_TITULO_EIXO,
                "labelColor": TINTA_2,
                "titleColor": TINTA_2,
                "titleFontWeight": 600,
                "gridColor": "#efeef5",
                "domainColor": "#dcdbe6",
                "tickColor": "#cfcfcf",
                "labelLimit": 360,
            },
            "legend": {"labelFontSize": F_EIXO, "titleFontSize": F_EIXO, "orient": "top", "symbolSize": 280, "labelLimit": 400},
            "header": {"labelFontSize": F_TITULO_EIXO, "titleFontSize": F_TITULO_EIXO, "labelFontWeight": "bold"},
        }
    }


def grafico(titulo: str, ch: alt.TopLevelMixin, sub: str = "", vh: int | None = None) -> None:
    """Gráfico dentro de um painel branco com título (estilo da referência).

    vh: altura do painel em % da altura da janela. O gráfico estica para preencher o painel,
    então a página cabe na tela sem rolar, em qualquer resolução.
    """
    with st.container(border=True):
        attr = f' data-h="{vh}"' if vh else ""
        st.markdown(f'<div class="painel-t"{attr}>{titulo}</div><div class="painel-s">{sub}</div>', unsafe_allow_html=True)
        if vh:
            sel = f'div[data-testid="stVerticalBlock"]:has(> div[data-testid="stElementContainer"] .painel-t[data-h="{vh}"])'
            st.markdown(
                f"<style>{sel} {{height:{vh}vh !important; min-height:{vh}vh !important; flex:0 0 auto !important;}} {sel} > div[data-testid=\"stElementContainer\"]:has([data-testid=\"stVegaLiteChart\"]) {{flex:1 1 0; min-height:0;}}</style>",
                unsafe_allow_html=True,
            )
            st.altair_chart(ch.properties(height="container"), width="stretch", height="stretch", theme=None)
        else:
            st.altair_chart(ch, width="stretch", theme=None)


def escala(cores: dict) -> alt.Scale:
    return alt.Scale(domain=list(cores), range=list(cores.values()))


def fmt(x: float, casas: int = 0) -> str:
    """Número no formato brasileiro."""
    s = f"{x:,.{casas}f}"
    return s.replace(",", "X").replace(".", ",").replace("X", ".")


def badge(texto: str, cor: str) -> str:
    return f'<span class="badge" style="background:{cor}">{texto}</span>'


def cabecalho(kicker: str, titulo: str) -> None:
    st.markdown(f'<div class="kicker">{kicker}</div>', unsafe_allow_html=True)
    st.title(titulo)


def kpis(itens: list[tuple], colunas: int | None = None) -> None:
    """Grade de indicadores com a mesma altura e largura.

    Cada item: (rótulo, valor[, subtítulo[, (texto do selo, cor)]]).
    """
    n = colunas or len(itens)
    html = []
    for k, it in enumerate(itens):
        rot, val = it[0], it[1]
        sub = it[2] if len(it) > 2 and it[2] else ""
        sel = f'<span class="badge-k" style="color:{it[3][1]}">{it[3][0]}</span>' if len(it) > 3 and it[3] else ""
        html.append(
            f'<div class="kpi" style="background:{GRADIENTES[k % len(GRADIENTES)]}"><div class="kpi-l">{rot}</div><div class="kpi-v">{val}</div>'
            f'<div class="kpi-s">{sub}</div>{sel}</div>'
        )
    st.markdown(f'<div class="grade" style="grid-template-columns:repeat({n},1fr)">{"".join(html)}</div>', unsafe_allow_html=True)


def cartoes(itens: list[tuple], colunas: int | None = None, altura: str = "", fonte: str = "") -> None:
    """Grade de cartões com a mesma altura. Cada item: (título, corpo html, cor da borda ou None).

    altura: min-height de cada cartão (ex.: "32vh") para ocupar a tela; fonte: font-size do corpo.
    """
    n = colunas or len(itens)
    extra = (f"min-height:{altura};" if altura else "") + (f"font-size:{fonte};" if fonte else "")
    html = []
    for titulo, corpo, cor in itens:
        borda = f"border-top:6px solid {cor};" if cor else ""
        html.append(f'<div class="card" style="{borda}{extra}"><h3>{titulo}</h3>{corpo}</div>')
    st.markdown(f'<div class="grade" style="grid-template-columns:repeat({n},1fr)">{"".join(html)}</div>', unsafe_allow_html=True)


def regua_slo(eixo: str = "y", cor: str = VERMELHO) -> alt.Chart:
    enc = {eixo: alt.datum(2.5)}
    return alt.Chart(UM).mark_rule(color=cor, strokeDash=[8, 5], strokeWidth=3).encode(**enc)


# --------------------------------------------------------------------------- dados
@st.cache_data
def carregar() -> dict[str, pd.DataFrame]:
    d = pd.read_csv(RAIZ / "data" / "processed" / "dataset.csv")
    d["perfil"] = d["strategy"].map({"mobile": "móvel", "desktop": "desktop"})
    d["inicio"] = pd.to_datetime(d["ts_inicio_utc"], utc=True).dt.tz_convert("America/Sao_Paulo").dt.tz_localize(None)
    return {
        "d": d,
        "hip": pd.read_csv(OUT / "tabela_hipoteses.csv"),
        "sli": pd.read_csv(OUT / "sli_lcp.csv"),
        "poder": pd.read_csv(OUT / "poder" / "poder.csv"),
        "aud": pd.read_csv(OUT / "impacto" / "auditorias_por_tipo.csv"),
        "expo": pd.read_csv(OUT / "impacto" / "exposicao.csv"),
    }


D = carregar()
d = D["d"]
d3 = d[d["tipo"] != "home"]  # a home fica fora dos testes
hip = D["hip"].set_index("hipotese")

# --------------------------------------------------------------------------- seções


def capa() -> None:
    cabecalho("Lab05 · Experimento em software real", "Desempenho e acessibilidade do site do Mercado Livre")
    kpis([("páginas medidas", "19"), ("execuções", "23"), ("medições validadas", "873"), ("dias de coleta", "7", "18 a 25/11/2026")])
    esq, dir_ = st.columns([1, 2], gap="large")
    with esq:
        don = pd.DataFrame({"status": ["realizadas", "perdidas"], "n": [23, 5]})
        anel = (
            alt.Chart(don)
            .mark_arc(innerRadius=80, outerRadius=125, stroke="#fff", strokeWidth=3)
            .encode(
                theta=alt.Theta("n:Q", stack=True),
                color=alt.Color("status:N", scale=alt.Scale(domain=["realizadas", "perdidas"], range=["#2a78d6", CINZA]), legend=alt.Legend(title=None)),
                tooltip=["status", "n"],
            )
        )
        centro = alt.Chart(pd.DataFrame({"t": ["82%"]})).mark_text(fontSize=46, fontWeight="bold", color=TINTA).encode(text="t:N")
        grafico("Execuções: 23 de 28 previstas", (anel + centro), vh=50)
    with dir_:
        porDia = d.groupby(["data_brt", "janela"]).size().reset_index(name="medições")
        porDia["data_brt"] = pd.to_datetime(porDia["data_brt"]).dt.strftime("%d/%m")
        grafico("Medições por dia e janela", 
            alt.Chart(porDia)
            .mark_bar(cornerRadiusTopLeft=5, cornerRadiusTopRight=5, stroke="#fff", strokeWidth=2)
            .encode(
                x=alt.X("data_brt:N", title=None, axis=alt.Axis(labelAngle=0)),
                y=alt.Y("medições:Q", title="medições"),
                color=alt.Color("janela:N", scale=escala(JANELA_CORES), legend=alt.Legend(title=None)),
                tooltip=["data_brt", "janela", "medições"],
            ), vh=50)
    st.markdown('<p class="nota">≤ 1 requisição/s · robots.txt respeitado · sem login · sem dados pessoais</p>', unsafe_allow_html=True)


def software() -> None:
    cabecalho("1 · O software", "Real, em operação e de alto impacto")
    kpis(
        [
            ("GMV no 3º tri. 2026", "US$ 22,8 bi", "América Latina · SEC 8-K"),
            ("compradores únicos ativos", "94 mi", "América Latina, 3T26"),
            ("visitas/mês vindas do Brasil", "175–280 mi", "Similarweb, Semrush, Conversion"),
            ("downloads do app", "500 mi+", "Google Play"),
        ]
    )
    cartoes(
        [
            ("✅ Real", "Site público<br>Empresa na Nasdaq (MELI)", "#2a78d6"),
            ("✅ Em operação", "Resultado 3T26 em 04/11/2026<br>App atualizado em 18/11/2026", "#eb6834"),
            ("✅ Alto impacto", "#1 marketplace do Brasil<br>#8 site mais acessado do país", "#1baf7a"),
        ]
    )
    st.markdown(
        '<p class="nota">Fontes: docs/evidencias.md e docs/impacto-fontes.md (acesso em 17–18/11 e 02/12/2026). Audiência é estimativa de terceiros.</p>',
        unsafe_allow_html=True,
    )


def pergunta() -> None:
    cabecalho("2 · Pergunta e caminho", "Pergunta de pesquisa")
    st.markdown(
        '<div class="pergunta">O site muda com o <b>tipo de página</b>, o <b>dispositivo</b> e o <b>horário</b>?<br>'
        "E o teste de laboratório reflete o <b>usuário real</b>?</div>",
        unsafe_allow_html=True,
    )
    def cx(txt: str, sub: str, cor: str) -> str:
        return f'<div class="caixa" style="background:{cor}"><div>{txt}<small>{sub}</small></div></div>'

    seta = '<div class="seta">→</div>'
    st.markdown(
        '<div class="fluxo">'
        + cx("GitHub Actions", "4×/dia", "#2a78d6") + seta
        + cx("API PageSpeed", "Insights", "#2a78d6") + seta
        + '<div class="pilha">' + cx("Lighthouse", "laboratório", "#6250d6") + cx("CrUX", "usuários reais", "#008300") + "</div>" + seta
        + cx("validate.py", "873 medições", "#eb6834") + seta
        + cx("Testes H1–H5", "+ Holm", "#eb6834")
        + "</div>",
        unsafe_allow_html=True,
    )
    kpis(
        [
            ("Tipo de página", "3 × 6 URLs", "categoria · busca · produto (+ home)"),
            ("Perfil", "móvel × desktop", "móvel = 4G lento e CPU 1,2× simulados"),
            ("Horário", "pico × madrugada", "20h07/22h07 × 03h07/05h07 BRT"),
        ]
    )


def categorias() -> None:
    cabecalho("3 · As 7 categorias de pesquisa", "Um quase-experimento de campo, quantitativo")
    linhas = [
        ("Natureza", "Aplicada", "Diagnóstico de um sistema em produção"),
        ("Objetivos", "Descritiva, explicativa em parte", "Só perfil (H1) e tipo × acessibilidade (H4) explicaram"),
        ("Abordagem", "Quantitativa", "ms, contagens, testes e tamanho de efeito"),
        ("Procedimentos", "Quase-experimento de campo", "Fatores escolhidos, URLs sem sorteio, sistema não controlado"),
        ("Tempo", "Longitudinal curto", "Medidas repetidas por 7 dias"),
        ("Controle", "Parcial", "Controla URLs, horários e perfil; não o ML nem a PSI"),
        ("Evidência", "Por hipótese", "Forte em H1 e H4, moderada em H3, fraca em H2"),
    ]
    corpo = "".join(f"<tr><td>{a}</td><td>{b}</td><td>{c}</td></tr>" for a, b, c in linhas)
    st.markdown(f'<table class="t7"><tr><th>Categoria</th><th>Classificação</th><th>Por quê</th></tr>{corpo}</table>', unsafe_allow_html=True)


def conceitos() -> None:
    cabecalho("4 · Conceitos da disciplina", "GQM: 1 objetivo, 5 perguntas, 1 métrica primária cada")
    perguntas = [
        ("Q1 · Perfil afeta o carregamento?", "LCP", "razão"),
        ("Q2 · Tipo de página afeta o LCP?", "LCP", "razão"),
        ("Q3 · Pico piora o servidor?", "TTFB", "razão"),
        ("Q4 · Quantas barreiras de acessibilidade?", "nº auditorias reprovadas", "contagem"),
        ("Q5 · Laboratório = usuário real?", "LCP × p75 CrUX", "razão / ordinal"),
    ]
    obj = '<div class="caixa obj">Objetivo: caracterizar desempenho e acessibilidade do mercadolivre.com.br do ponto de vista do usuário</div>'
    liga = "".join('<div class="liga">│</div>' for _ in perguntas)
    qs = "".join(f'<div class="caixa" style="background:#2a78d6">{q}</div>' for q, _, _ in perguntas)
    ms = "".join(f'<div class="caixa" style="background:#eb6834"><div>{m}<small>{e}</small></div></div>' for _, m, e in perguntas)
    st.markdown(f'<div class="gqm">{obj}{liga}{qs}{liga}{ms}</div>', unsafe_allow_html=True)
    cartoes(
        [
            ("ISO/IEC 25010:2023", "Desempenho = comportamento temporal<br>Acessibilidade = inclusividade", "#2a78d6"),
            ("Escalas", "Tempos: razão, analisados em log<br>Notas 0–100: ordinais (só mediana)", "#eb6834"),
            ("Goodhart · Campbell · McNamara", "Nenhuma nota 0–100 é métrica primária", "#1baf7a"),
        ]
    )


def labs() -> None:
    cabecalho("5 · Reaproveitamento dos labs", "O que veio dos Labs 01–04")
    cartoes(
        [
            ("Lab01", 'Coleta por API + Kanban<br><span class="nota">Novo: coleta agendada e limite ético</span>', "#2a78d6"),
            ("Lab02", 'Fatores definidos antes<br><span class="nota">Novo: fatorial com URLs como objetos</span>', "#eb6834"),
            ("Lab03", 'Medir a operação (DORA)<br><span class="nota">Novo: SLI de LCP ≤ 2,5 s</span>', "#1baf7a"),
            ("Lab04", 'Teste pela escala + poder<br><span class="nota">Novo: efeito mínimo detectável</span>', "#6250d6"),
        ]
    )
    p = D["poder"].copy()
    nomes = {"H2": "H2 · LCP por tipo", "H3": "H3 · TTFB pico", "H4": "H4 · auditorias por tipo"}
    p["hipótese"] = p["hipotese"].map(nomes)
    cores = dict(zip(nomes.values(), ["#2a78d6", "#eb6834", "#1baf7a"]))
    linhas = (
        alt.Chart(p)
        .mark_line(strokeWidth=4, interpolate="monotone", point=alt.OverlayMarkDef(size=130, filled=True))
        .encode(
            x=alt.X("razao:Q", title="efeito simulado (razão entre grupos)", scale=alt.Scale(domain=[1, 2]), axis=alt.Axis(tickCount=6)),
            y=alt.Y("poder:Q", title="poder", axis=alt.Axis(format="%", tickCount=5)),
            color=alt.Color("hipótese:N", scale=escala(cores), legend=alt.Legend(title=None)),
            tooltip=["hipótese", "razao", alt.Tooltip("poder:Q", format=".0%")],
        )
    )
    meta = alt.Chart(UM).mark_rule(color=VERMELHO, strokeDash=[8, 5], strokeWidth=3).encode(y=alt.datum(0.8))
    meta_t = alt.Chart(UM).mark_text(align="left", dy=-14, color=VERMELHO, fontSize=F_ROTULO, fontWeight="bold").encode(
        x=alt.datum(1.01), y=alt.datum(0.8), text=alt.datum("poder 0,8")
    )
    areas = alt.Chart(p).mark_area(opacity=0.16, interpolate="monotone").encode(
        x="razao:Q", y=alt.Y("poder:Q", stack=None), color=alt.Color("hipótese:N", scale=escala(cores), legend=None)
    )
    grafico("Simulação de poder (Lab04): qual efeito o desenho enxerga?", alt.layer(areas, linhas, meta, meta_t), "poder × efeito simulado · 6 URLs por tipo, 7 dias", vh=40)
    kpis(
        [
            ("H3 detecta a partir de", "1,12×"),
            ("H4 detecta a partir de", "1,50×"),
            ("H2 detecta só a partir de", "1,75×"),
            ("erro tipo I observado", "0,04–0,06"),
        ]
    )


# ----------------------------------------------------------------- resultados


def resumo_hipoteses() -> None:
    kpis(
        [
            ("H1 · Perfil → LCP", "3,58×", "", ("rejeita H0", VERMELHO)),
            ("H2 · Tipo → LCP", "p = 0,53", "", ("inconclusivo", CINZA)),
            ("H3 · Pico → TTFB", "1,05×", "", ("não rejeita H0", CINZA)),
            ("H4 · Tipo → acessib.", "ε² = 0,75", "", ("rejeita H0", VERMELHO)),
            ("H5 · Lab = campo?", "κ = −0,10", "", ("não concorda", VERMELHO)),
        ]
    )


def h1() -> None:
    kpis(
        [
            ("LCP móvel / desktop", "3,58×", "IC 95%: 3,44 a 3,72 · p de Holm < 0,001", ("rejeita H0", VERMELHO)),
            ("URLs mais lentas no móvel", "18 de 18", "Cliff's delta = 1,00"),
            ("medições ≤ 2,5 s no desktop", "99%", "limiar \"bom\" das Core Web Vitals"),
            ("medições ≤ 2,5 s no móvel", "0%", "nenhuma, em nenhum tipo ou horário"),
        ]
    )
    esq, dir_ = st.columns([3, 2], gap="large")
    with esq:
        u = d3.groupby(["slot_id", "tipo", "perfil"])["lcp_ms"].median().reset_index()
        u["s"] = u["lcp_ms"] / 1000
        ordem = u[u.perfil == "móvel"].sort_values("s")["slot_id"].tolist()
        base = alt.Chart().encode(y=alt.Y("slot_id:N", sort=ordem, title=None))
        regua = base.mark_rule(color="#c9c9c9", strokeWidth=4).encode(x="min(s):Q", x2="max(s):Q")
        pts = base.mark_circle(size=260, opacity=1, stroke="#fff", strokeWidth=2).encode(
            x=alt.X("s:Q", title="LCP mediano (s)", axis=alt.Axis(tickCount=10)),
            color=alt.Color("perfil:N", scale=escala(PERFIL_CORES), legend=alt.Legend(title=None)),
            tooltip=["slot_id", "tipo", "perfil", alt.Tooltip("s:Q", format=".2f", title="LCP (s)")],
        )
        grafico("LCP mediano de cada URL: desktop × móvel", alt.layer(regua, pts, regua_slo("x"), data=u), vh=57)
    with dir_:
        s = D["sli"]
        s = s[s.tipo != "home"].groupby(["tipo", "strategy"])[["n", "cumpre"]].sum().reset_index()
        s["perfil"] = s["strategy"].map({"mobile": "móvel", "desktop": "desktop"})
        s["sli"] = s["cumpre"] / s["n"]
        s["rot"] = (s["sli"] * 100).round(0).astype(int).astype(str) + "%"
        b = alt.Chart().encode(
            x=alt.X("tipo:N", title=None, sort=list(TIPO_CORES), axis=alt.Axis(labelAngle=0)),
            xOffset=alt.XOffset("perfil:N", sort=list(PERFIL_CORES)),
            y=alt.Y("sli:Q", title=None, axis=alt.Axis(format="%"), scale=alt.Scale(domain=[0, 1.12])),
        )
        grafico("% das medições com LCP ≤ 2,5 s", 
            alt.layer(
                b.mark_bar(cornerRadiusTopLeft=5, cornerRadiusTopRight=5, stroke="#fff", strokeWidth=3).encode(
                    color=alt.Color("perfil:N", scale=escala(PERFIL_CORES), legend=alt.Legend(title=None))
                ),
                b.mark_text(dy=-16, fontSize=F_ROTULO, fontWeight="bold", color=TINTA).encode(text="rot:N"),
                data=s,
            ), vh=57)


def h2() -> None:
    kpis(
        [
            ("Kruskal-Wallis (móvel)", "p = 0,53", "n = 18 URLs", ("inconclusivo · baixo poder", CINZA)),
            ("tamanho do efeito ε²", "0,08", "IC 95%: 0,01 a 0,65: o dado não decide"),
            ("desktop (sensibilidade)", "p = 0,011", "fora do Holm"),
        ]
    )
    m = d3[d3.strategy == "mobile"].copy()
    m["s"] = m["lcp_ms"] / 1000
    idx = {t: i for i, t in enumerate(TIPO_CORES)}
    m["idx"] = m["tipo"].map(idx)
    eixo_x = alt.X(
        "lo:Q",
        title=None,
        scale=alt.Scale(domain=[-0.6, 2.6]),
        axis=alt.Axis(values=[0, 1, 2], labelExpr="['categoria','busca','produto'][datum.value]", grid=False, labelFontSize=F_TITULO_EIXO, labelFontWeight="bold"),
    )
    violino = (
        alt.Chart()
        .transform_density("s", as_=["s", "dens"], groupby=["tipo", "idx"], extent=[1.5, 12], bandwidth=0.35, steps=200)
        .transform_joinaggregate(maxd="max(dens)", groupby=["tipo"])
        .transform_calculate(lo="datum.idx - 0.44 * datum.dens / datum.maxd", hi="datum.idx + 0.44 * datum.dens / datum.maxd")
        .mark_area(orient="horizontal", opacity=0.9)
        .encode(y=alt.Y("s:Q", title="LCP (s)"), x=eixo_x, x2="hi:Q", color=alt.Color("tipo:N", scale=escala(TIPO_CORES), legend=None))
    )
    med = m.groupby(["slot_id", "tipo", "idx"])["s"].median().reset_index()
    pontos = (
        alt.Chart(med)
        .mark_circle(size=200, color="#ffffff", opacity=1, stroke=TINTA, strokeWidth=2.5)
        .encode(x=alt.X("idx:Q", scale=alt.Scale(domain=[-0.6, 2.6])), y="s:Q", tooltip=["slot_id", "tipo", alt.Tooltip("s:Q", format=".2f", title="LCP mediano (s)")])
    )
    grafico(
        "Distribuição do LCP no perfil móvel, por tipo de página",
        alt.layer(violino, regua_slo("y"), data=m) + pontos,
        "bolinhas brancas: mediana de cada URL · categorias bimodais (≈ 3 s ou ≈ 10 s) · linha vermelha: 2,5 s",
        vh=57,
    )


def h3() -> None:
    kpis(
        [
            ("TTFB pico / madrugada", "1,05×", "IC 95%: 0,97 a 1,13", ("não rejeita H0", CINZA)),
            ("p de Holm", "0,47", "Cliff's delta = 0,07"),
            ("TTFB típico", "9–28 ms", "provável borda de CDN"),
        ]
    )
    esq, dir_ = st.columns([3, 2], gap="large")
    with esq:
        r = d.groupby(["run_id", "janela"]).agg(inicio=("inicio", "min"), ttfb=("ttfb_ms", "median")).reset_index()
        media, dp = r["ttfb"].mean(), r["ttfb"].std()
        lim = pd.DataFrame(
            {"y": [media, media + 3 * dp, max(media - 3 * dp, 0)], "linha": ["média", "+3σ", "−3σ"], "x": r["inicio"].max()}
        )
        eixo_t = alt.X("inicio:T", title=None, axis=alt.Axis(format="%d/%m", tickCount=7, labelAngle=0))
        linha = alt.Chart(r).mark_line(color="#c9c9c9", strokeWidth=3).encode(x=eixo_t, y=alt.Y("ttfb:Q", title="TTFB mediano (ms)"))
        pts = (
            alt.Chart(r)
            .mark_circle(size=240, opacity=1, stroke="#fff", strokeWidth=2)
            .encode(
                x="inicio:T",
                y="ttfb:Q",
                color=alt.Color("janela:N", scale=escala(JANELA_CORES), legend=alt.Legend(title=None)),
                tooltip=[alt.Tooltip("inicio:T", format="%d/%m %H:%M"), "janela", alt.Tooltip("ttfb:Q", format=".1f")],
            )
        )
        r_media = alt.Chart(lim[lim.linha == "média"]).mark_rule(strokeDash=[8, 5], strokeWidth=3, color=TINTA_2).encode(y="y:Q")
        r_lim = alt.Chart(lim[lim.linha != "média"]).mark_rule(strokeDash=[8, 5], strokeWidth=3, color=VERMELHO).encode(y="y:Q")
        rot = alt.Chart(lim).mark_text(align="left", dx=8, fontSize=F_EIXO, fontWeight="bold", color=TINTA_2).encode(y="y:Q", x="x:T", text="linha:N")
        grafico("Control chart: TTFB mediano por execução", (r_media + r_lim + linha + pts + rot), vh=57)
    with dir_:
        f = pd.DataFrame(
            {
                "efeito": ["H1 · LCP móvel/desktop", "H3 · TTFB pico/madrugada"],
                "r": [hip.loc["H1", "efeito"], hip.loc["H3", "efeito"]],
                "lo": [hip.loc["H1", "ic_inf"], hip.loc["H3", "ic_inf"]],
                "hi": [hip.loc["H1", "ic_sup"], hip.loc["H3", "ic_sup"]],
            }
        )
        f["rot"] = f["r"].map(lambda v: fmt(v, 2) + "×")
        log = alt.Scale(type="log", domain=[0.8, 4.5], nice=False)
        fb = alt.Chart(f).encode(y=alt.Y("efeito:N", title=None, axis=alt.Axis(labelFontWeight="bold")))
        forest = (
            fb.mark_rule(strokeWidth=6, color="#2a78d6").encode(x=alt.X("lo:Q", scale=log, title="razão (escala log; 1 = sem efeito)"), x2="hi:Q")
            + fb.mark_circle(size=380, color="#2a78d6", opacity=1).encode(x=alt.X("r:Q", scale=log), tooltip=["efeito", "rot", "lo", "hi"])
            + fb.mark_text(dy=-26, fontSize=F_ROTULO + 2, fontWeight="bold", color=TINTA).encode(x=alt.X("r:Q", scale=log), text="rot:N")
            + alt.Chart(UM).mark_rule(color=TINTA_2, strokeDash=[5, 5], strokeWidth=2).encode(x=alt.datum(1))
        )
        grafico("Tamanho do efeito (razão, IC 95%)", forest, vh=57)


def h4() -> None:
    kpis(
        [
            ("tamanho do efeito ε²", "0,75", "IC 95%: 0,73 a 0,91", ("rejeita H0 · efeito grande", VERMELHO)),
            ("reprovadas (mediana)", "2 × 4 × 4", "categoria × busca × produto"),
            ("p de Holm", "0,005", "regras automáticas ≠ conformidade WCAG"),
        ]
    )
    a = D["aud"].copy()
    ordem = a.sort_values("total_urls", ascending=False)["auditoria"].tolist()
    esq, dir_ = st.columns([3, 2], gap="large")
    with esq:
        longo = a.melt(id_vars=["auditoria", "total_urls"], value_vars=list(TIPO_CORES), var_name="tipo", value_name="urls")
        base = alt.Chart(longo).encode(
            x=alt.X("tipo:N", title=None, sort=list(TIPO_CORES), axis=alt.Axis(orient="top", labelAngle=0, labelFontSize=F_TITULO_EIXO, labelFontWeight="bold")),
            y=alt.Y("auditoria:N", title=None, sort=ordem),
        )
        calor = base.mark_rect(stroke="#fff", strokeWidth=4, cornerRadius=5).encode(
            color=alt.Color("urls:Q", scale=alt.Scale(domain=[0, 6], range=["#eef4fc", "#104281"]), legend=None),
            tooltip=["auditoria", "tipo", "urls"],
        )
        txt = base.mark_text(fontSize=F_ROTULO + 3, fontWeight="bold").encode(
            text="urls:Q", color=alt.condition("datum.urls >= 3", alt.value("white"), alt.value(TINTA))
        )
        grafico("URLs (de 6) que reprovam cada auditoria", (calor + txt), "contraste e alvos de toque falham nas 18 URLs", vh=57)
    with dir_:
        bar = alt.Chart(a).encode(
            y=alt.Y("auditoria:N", sort=ordem, title=None, axis=alt.Axis(labels=False, ticks=False)),
            x=alt.X("total_urls:Q", title="URLs (de 18)", scale=alt.Scale(domain=[0, 20]), axis=alt.Axis(tickCount=5)),
        )
        grafico("Alcance: em quantas das 18 URLs", sub="busca e produto somam as barreiras de leitor de tela", ch=
            (
                bar.mark_bar(
                    color=alt.Gradient(gradient="linear", stops=[alt.GradientStop(color="#4a00e0", offset=0), alt.GradientStop(color="#b06ef5", offset=1)], x1=0, x2=1, y1=0, y2=0),
                    cornerRadiusTopRight=5, cornerRadiusBottomRight=5, height=alt.RelativeBandSize(0.62)).encode(tooltip=["auditoria", "total_urls", "quem_e_afetado"])
                + bar.mark_text(align="left", dx=8, fontSize=F_ROTULO + 1, fontWeight="bold", color=TINTA).encode(text="total_urls:Q")
            ), vh=57)


def h5() -> None:
    m = d3[d3.strategy == "mobile"]
    pares = m.groupby(["slot_id", "tipo"]).agg(sint=("lcp_ms", "median"), crux=("crux_lcp_p75_ms", "median")).dropna().reset_index()
    pares[["sint", "crux"]] = pares[["sint", "crux"]] / 1000
    kpis(
        [
            ("laboratório − campo", "+1,96 s", "média (Bland-Altman)", ("laboratório ≠ usuário real", VERMELHO)),
            ("URLs com laboratório acima", "17 de 18"),
            ("correlação (Spearman)", "ρ = 0,05"),
            ("concordância FAST/AVG/SLOW", "κ = −0,10"),
        ]
    )
    lim = [0, 10.5]
    diag = alt.Chart(pd.DataFrame({"x": lim, "y": lim})).mark_line(color=TINTA_2, strokeDash=[8, 6], strokeWidth=3).encode(x="x:Q", y="y:Q")
    diag_t = alt.Chart(UM).mark_text(align="right", dx=-24, dy=-14, fontSize=F_ROTULO, fontWeight="bold", color=TINTA_2).encode(
        x=alt.datum(9.4), y=alt.datum(9.4), text=alt.datum("laboratório = campo")
    )
    pts = alt.Chart(pares).mark_circle(size=380, opacity=1, stroke="#fff", strokeWidth=2).encode(
        x=alt.X("sint:Q", title="LCP sintético, mediana (s)", scale=alt.Scale(domain=lim), axis=alt.Axis(tickCount=6)),
        y=alt.Y("crux:Q", title="LCP p75 do CrUX (s)", scale=alt.Scale(domain=lim)),
        color=alt.Color("tipo:N", scale=escala(TIPO_CORES), legend=alt.Legend(title=None)),
        tooltip=["slot_id", "tipo", alt.Tooltip("sint:Q", format=".2f"), alt.Tooltip("crux:Q", format=".2f")],
    )
    grafico("LCP sintético (móvel) × p75 dos usuários reais (CrUX), por URL", alt.layer(diag, diag_t, regua_slo("y"), pts), vh=57)


def resultados() -> None:
    cabecalho("6 · Resultados", "5 hipóteses, testes bilaterais com Holm")
    abas = st.tabs(["H1 · Perfil", "H2 · Tipo de página", "H3 · Horário", "H4 · Acessibilidade", "H5 · Laboratório × campo"])
    for aba, fn in zip(abas, [h1, h2, h3, h4, h5]):
        with aba:
            fn()


def ameacas() -> None:
    cabecalho("7 · Ameaças à validade", "4 tipos, cada um com mitigação")
    itens = [
        ("Conclusão", "#2a78d6", "6 URLs por tipo · 23 de 28 execuções", "tamanho de efeito + IC, Holm, efeito mínimo detectável"),
        ("Interna", "#eb6834", "esquenta da Black Friday · pico e madrugada em dias diferentes", "calendário registrado, efeito aleatório de dia"),
        ("Construto", "#6250d6", "móvel é simulação · laboratório ≠ campo (H5 confirmou)", "só comparações relativas, CrUX como referência"),
        ("Externa", "#008300", "teste roda na América do Norte · 19 páginas, 1 semana", "conclusões limitadas a essas páginas e semana"),
    ]
    cartoes([(t, f"⚠️ {risco}<br><br>🛡️ {mit}", cor) for t, cor, risco, mit in itens], colunas=2, altura="34vh", fonte="1.45rem")


def impacto() -> None:
    cabecalho("8 · Impacto para quem usa", "O que isso significa no mundo real")
    kpis(
        [
            ("horas de espera a mais por mês no celular", "30–146 mil", "3,08 s × visitas do Brasil × parcela móvel"),
            ("visitas/mês de pessoas com deficiência visual", "≈ 8,7 mi", "IBGE 3,1% · todas em páginas com contraste insuficiente"),
            ("URLs acima de 2,5 s no p75 real (CrUX)", "9 de 18", "o problema não é só do laboratório"),
        ]
    )
    esq, dir_ = st.columns(2, gap="large")
    with esq:
        e = D["expo"].melt(id_vars=["grupo", "prevalencia"], value_vars=["visitas_mes_baixo", "visitas_mes_central"], var_name="cenário", value_name="v")
        e["cenário"] = e["cenário"].map({"visitas_mes_baixo": "cenário baixo", "visitas_mes_central": "cenário central"})
        e["grupo"] = e["grupo"].map(
            {"visual": "visual", "motora_membros_superiores": "motora", "mental_intelectual": "mental/intelectual", "qualquer_deficiencia": "qualquer deficiência"}
        )
        e["mi"] = e["v"] / 1e6
        e["rot"] = e["mi"].map(lambda v: fmt(v, 1))
        cen = {"cenário baixo": "#86b6ef", "cenário central": "#1c5cab"}
        b = alt.Chart(e).encode(
            y=alt.Y("grupo:N", title=None, sort=["qualquer deficiência", "visual", "mental/intelectual", "motora"]),
            x=alt.X("mi:Q", title="milhões de visitas/mês", scale=alt.Scale(domain=[0, 30])),
            yOffset=alt.YOffset("cenário:N"),
        )
        grafico("Visitas/mês potencialmente expostas (milhões)", 
            (
                b.mark_bar(cornerRadiusTopRight=5, cornerRadiusBottomRight=5, stroke="#fff", strokeWidth=3).encode(
                    color=alt.Color("cenário:N", scale=escala(cen), legend=alt.Legend(title=None)),
                    tooltip=["grupo", "cenário", alt.Tooltip("mi:Q", format=".1f")],
                )
                + b.mark_text(align="left", dx=8, fontSize=F_EIXO, fontWeight="bold", color=TINTA).encode(text="rot:N")
            ), vh=48)
    with dir_:
        cr = d3[d3.strategy == "mobile"].groupby(["slot_id", "tipo"])["crux_lcp_p75_ms"].median().reset_index()
        cr["s"] = cr["crux_lcp_p75_ms"] / 1000
        cr["situação"] = cr["s"].map(lambda v: "acima de 2,5 s" if v > 2.5 else "até 2,5 s")
        barras = alt.Chart(cr).mark_bar(cornerRadiusTopRight=5, cornerRadiusBottomRight=5).encode(
            y=alt.Y("slot_id:N", sort="-x", title=None),
            x=alt.X("s:Q", title="LCP p75 (s)"),
            color=alt.Color("situação:N", scale=alt.Scale(domain=["acima de 2,5 s", "até 2,5 s"], range=[VERMELHO, "#2a78d6"]), legend=alt.Legend(title=None)),
            tooltip=["slot_id", "tipo", alt.Tooltip("s:Q", format=".2f")],
        )
        grafico("LCP p75 dos usuários reais por URL (CrUX, móvel)", (barras + regua_slo("x", TINTA)), vh=48)
    st.markdown('<div class="painel-t2">❌ Não é possível afirmar</div>', unsafe_allow_html=True)
    nao = ["experiência em redes brasileiras", "login, checkout ou app", "a causa das diferenças", "outras semanas", "conformidade com o WCAG", "o TTFB que o brasileiro vê"]
    st.markdown(" ".join(badge(t, TINTA_2) for t in nao), unsafe_allow_html=True)


def conclusao() -> None:
    cabecalho("Conclusão", "O que o estudo mostrou e o que significa")
    cartoes(
        [
            (
                "O estudo mostrou",
                "📱 Perfil móvel domina: <b>3,6× mais lento</b><br><br>"
                "♿ Categorias violam <b>menos</b> regras de acessibilidade<br><br>"
                "🕗 Horário não piorou o TTFB · tipo não decide o LCP<br><br>"
                "🧪 Laboratório <b>não substitui</b> o campo",
                "#2a78d6",
            ),
            (
                "Para quem usa",
                "⏳ No celular, a espera passa do limiar em <b>metade</b> das páginas<br><br>"
                "👁️ Contraste e alvos de toque falham em <b>todas</b> as páginas<br><br>"
                "🔊 Busca e produto: mais barreiras para <b>leitor de tela</b>",
                "#eb6834",
            ),
        ],
        altura="62vh",
        fonte="1.6rem",
    )
    st.markdown(
        '<p class="nota">Vale para 19 páginas populares do ML, medidas pela PSI, na semana de esquenta da Black Friday de 2026 · '
        "github.com/ArlindoSPJr/Lab05-ExperimentacaoDeSoftware</p>",
        unsafe_allow_html=True,
    )


SECOES = {
    "Capa": capa,
    "1 · O software": software,
    "2 · Pergunta": pergunta,
    "3 · 7 categorias": categorias,
    "4 · Conceitos (GQM)": conceitos,
    "5 · Labs anteriores": labs,
    "6 · Resultados": resultados,
    "7 · Ameaças": ameacas,
    "8 · Impacto": impacto,
    "Conclusão": conclusao,
}

with st.sidebar:
    st.markdown('<div class="logo"><span class="marca"></span>LAB05 · ML</div>', unsafe_allow_html=True)
    escolha = st.radio("Seção", list(SECOES), label_visibility="collapsed")

SECOES[escolha]()
