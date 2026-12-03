# Lab05 — Desempenho e acessibilidade do site do Mercado Livre

Trabalho do Lab05 ("Experimento em Software Real") da disciplina Laboratório de Experimentação de Software, Engenharia de Software, PUC Minas.

## Sobre o estudo

O grupo mede, de fora e como um usuário comum, o **desempenho** e a **acessibilidade** do site do Mercado Livre (mercadolivre.com.br). As medições vêm da API do **PageSpeed Insights** (PSI), chamada por um workflow agendado no **GitHub Actions**. O estudo compara tipos de página, perfis de dispositivo (móvel e desktop) e horários, e verifica se a medição sintética reflete os usuários reais.

O objeto de estudo é o site em operação. GitHub e GitHub Actions são só instrumentos de coleta. A coleta respeita no máximo 1 requisição por segundo, o `robots.txt` e os termos de uso, e não usa login nem coleta dados pessoais ([`docs/etica.md`](docs/etica.md)).

- **Dashboard da apresentação (Streamlit):** **https://lab05-mercadolivre.streamlit.app/** (código em [`dashboard/app.py`](dashboard/app.py); para rodar localmente: `streamlit run dashboard/app.py`)
- **Documento final:** [`docs/documento-final.md`](docs/documento-final.md)
- **Design do estudo:** [`docs/superpowers/specs/2026-11-16-mercadolivre-desempenho-acessibilidade-design.md`](docs/superpowers/specs/2026-11-16-mercadolivre-desempenho-acessibilidade-design.md)
- **Kanban (GitHub Projects):** **https://github.com/users/ArlindoSPJr/projects/7**

## Reproduzir a análise

Os dados da coleta já estão no repositório, então **não é preciso** chave da API nem nova coleta para refazer a análise.

### 1. Preparar o ambiente

Requer Python 3.12 ou mais novo (o workflow usa 3.12; a reprodução foi conferida também com 3.13) e `git`.

```bash
git clone https://github.com/ArlindoSPJr/Lab05-ExperimentacaoDeSoftware.git
cd Lab05-ExperimentacaoDeSoftware
python -m venv .venv
```

Ative o ambiente virtual:

| Sistema | Comando |
|---|---|
| Linux / macOS | `source .venv/bin/activate` |
| Windows (PowerShell) | `.venv\Scripts\Activate.ps1` |
| Windows (Git Bash) | `source .venv/Scripts/activate` |

No Windows, se `python` abrir a Microsoft Store, use o lançador `py` no lugar (`py -m venv .venv`). Depois de ativar o ambiente, `python` já aponta para o do `.venv`.

```bash
python -m pip install -r requirements.txt
```

### 2. Rodar os testes

```bash
pytest
```

Saída esperada: `65 passed` (com alguns avisos do `statsmodels` sobre convergência, que não são falhas). A configuração está em [`pyproject.toml`](pyproject.toml).

### 3. Rodar a análise

```bash
python analysis/analise.py --input data/processed/dataset.csv
```

Leva poucos segundos e grava em [`analysis/out/`](analysis/out/) o relatório ([`relatorio.md`](analysis/out/relatorio.md)), as tabelas (`tabela_hipoteses.csv`, `descritiva_agregado.csv`, `sli_lcp.csv` etc.) e os gráficos. Para não sobrescrever os arquivos versionados, use `--out <outra pasta>`.

Os resultados saem iguais aos versionados. Em outra máquina, o `git status` pode mostrar alguns CSVs e PNGs como alterados: as diferenças são de ponto flutuante na 15ª casa decimal (da ordem de 10⁻¹²) e de renderização dos gráficos, e não mudam nenhum número citado no documento.

### 4. (Opcional) Refazer a validação

```bash
python scripts/validate.py --out /tmp/dataset.csv --anomalias /tmp/anomalias.md
```

Lê os CSVs brutos de [`data/raw/`](data/raw/), aplica as regras de descarte e o recorte da coleta principal (de 18/11/2026 18h00 a 25/11/2026 08h00 BRT, pelo `ts_inicio_utc`) e grava o dataset consolidado. Sem `--out` e `--anomalias`, ele sobrescreve [`data/processed/dataset.csv`](data/processed/dataset.csv) e a seção de validação de [`docs/anomalias.md`](docs/anomalias.md). O resumo impresso deve mostrar 1 linha descartada por erro, 5 execuções ausentes e 2 remanejadas.

### 5. (Opcional) Piloto e simulação de poder

```bash
python analysis/piloto.py   # análise do piloto -> analysis/out/piloto/
python analysis/poder.py    # efeito mínimo detectável e erro tipo I -> analysis/out/poder/ (cerca de 4 min)
```

## Onde estão os dados

| O quê | Onde | Detalhes |
|---|---|---|
| URLs do estudo e reservas | [`config/urls.csv`](config/urls.csv) | critério de seleção em [`docs/urls-selecao.md`](docs/urls-selecao.md) |
| CSVs brutos, um por dia (BRT) | [`data/raw/`](data/raw/) | disparos manuais de teste ficam em `data/raw/testes/` e não entram na análise |
| Dataset validado | [`data/processed/dataset.csv`](data/processed/dataset.csv) | 873 linhas, 23 execuções; dicionário das colunas em [`docs/dados.md`](docs/dados.md) |
| Validação, anomalias e exclusões | [`docs/anomalias.md`](docs/anomalias.md) | |
| Saídas da análise | [`analysis/out/`](analysis/out/) | |
| JSONs completos da PSI (fora do git) | release [`coleta-principal`](https://github.com/ArlindoSPJr/Lab05-ExperimentacaoDeSoftware/releases/tag/coleta-principal) | `json-brutos.zip` (as 23 execuções, 873 JSONs), `json-fora-do-conjunto.zip` e manifestos com SHA-256 ([`docs/dados.md`](docs/dados.md#jsons-brutos-release-coleta-principal-b-8)) |

## Rodar a coleta

A coleta principal terminou em 25/11/2026 às 05h07 BRT e o agendamento foi desligado. Esta parte só serve para quem quiser repetir o método. **Respeite as regras de ética**: chamadas em sequência, sem aumentar o volume, só URLs permitidas pelo `robots.txt`.

- **Localmente:** obtenha uma chave da API do PageSpeed Insights no Google Cloud e rode

  ```bash
  export PSI_API_KEY=<sua chave>        # PowerShell: $env:PSI_API_KEY = "<sua chave>"
  python scripts/collect.py --out data/raw/testes --estado data/raw/testes/estado_reservas.json
  ```

  Isso faz 38 chamadas (19 URLs × 2 perfis) e leva alguns minutos. Use `data/raw/testes/` para não misturar com os dados da coleta principal.
- **No GitHub Actions:** o workflow [`.github/workflows/collect.yml`](.github/workflows/collect.yml) usa o segredo `PSI_API_KEY` do repositório. Um disparo manual (`gh workflow run collect.yml`) grava em `data/raw/testes/`. Os disparos agendados passam pelo porteiro ([`scripts/porteiro.py`](scripts/porteiro.py)), que deixa medir só uma tentativa por horário; o funcionamento e o agendador externo estão em [`docs/agendador.md`](docs/agendador.md).

## Estrutura

```
config/urls.csv             URLs do estudo e reservas
scripts/collect.py          coleta pela API da PSI (ordem sorteada, novas tentativas, detecção de bloqueio)
scripts/porteiro.py         decide se uma tentativa agendada deve medir
scripts/validate.py         validação e dataset consolidado
.github/workflows/          workflow da coleta
data/raw/                   CSVs brutos por dia
data/processed/             dataset validado
analysis/                   análise (analise.py, stats.py), piloto e simulação de poder
analysis/out/               relatórios, tabelas e gráficos gerados
tests/                      testes (pytest)
docs/                       proposta, ética, evidências, dados, anomalias, ameaças, documento final
```
