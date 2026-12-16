# Rare academic trading-strategy papers

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25160842.svg)](https://doi.org/10.5281/zenodo.25160842) [![Dataset on Hugging Face](https://huggingface.co/datasets/huggingface/badges/resolve/main/dataset-on-hf-sm.svg)](https://huggingface.co/datasets/market-graphs/rare-quant-strategies)

59 papers from the MarketGraphs Praxis library of over 6,000. A paper is rare when few other papers in its asset class are like it. Each one comes with the reason it is rare, in our own words. Up to 50 new papers every month, one strategy family of an asset class at a time.

Our MCP with 91 more variables, such as costs, inputs, and turnover, to sort & reproduce papers on: https://market-graphs.com/praxis

## Take part

Which asset class should we read next? Open one and give it a thumbs up. [All votes](https://github.com/market-graphs/rare-quant-strategies/issues?q=is%3Aissue+is%3Aopen+label%3Avote+sort%3Areactions-%2B1-desc)

<!-- votes:start -->
<table>
<tr><th align="left" width="166"><a href="https://github.com/market-graphs/rare-quant-strategies/issues/1">Commodities</a></th><th align="left" width="166"><a href="https://github.com/market-graphs/rare-quant-strategies/issues/2">FX</a></th><th align="left" width="166"><a href="https://github.com/market-graphs/rare-quant-strategies/issues/3">Equity indices</a></th><th align="left" width="166"><a href="https://github.com/market-graphs/rare-quant-strategies/issues/4">Volatility and options</a></th><th align="left" width="166"><a href="https://github.com/market-graphs/rare-quant-strategies/issues/5">Multi-asset</a></th><th align="left" width="170"><a href="https://github.com/market-graphs/rare-quant-strategies/issues/6">More of equities</a></th></tr>
<tr><td>0 votes</td><td>0 votes</td><td>0 votes</td><td>0 votes</td><td>0 votes</td><td>0 votes</td></tr>
</table>
<!-- votes:end -->

Propose: [a paper](https://github.com/market-graphs/rare-quant-strategies/issues/new?template=1-propose-a-paper.yml) · [a correction](https://github.com/market-graphs/rare-quant-strategies/issues/new?template=2-correct-a-row.yml) · [a removal](https://github.com/market-graphs/rare-quant-strategies/issues/new?template=3-remove-a-paper.yml) · [any other change](https://github.com/market-graphs/rare-quant-strategies/issues/new?template=4-propose-a-change.yml)

## Browse

<table>
<tr><th align="left" width="250">Rare by</th><th align="left" width="250">Papers</th><th align="left" width="250">Strategy family</th><th align="left" width="250">Papers</th></tr>
<tr><td><a href="rare/cause.md">Cause</a></td><td>13</td><td><a href="families/momentum.md">Momentum</a></td><td>17</td></tr>
<tr><td><a href="rare/signal_definition.md">Signal</a></td><td>12</td><td><a href="families/value.md">Value</a></td><td>12</td></tr>
<tr><td><a href="rare/data.md">Data</a></td><td>8</td><td><a href="families/event.md">Event</a></td><td>9</td></tr>
<tr><td><a href="rare/geography.md">Geography</a></td><td>7</td><td><a href="families/flows.md">Flows</a></td><td>8</td></tr>
<tr><td><a href="rare/research_design.md">Research design</a></td><td>5</td><td><a href="families/lead_lag.md">Lead-lag</a></td><td>8</td></tr>
<tr><td><a href="rare/what_is_ranked.md">What is ranked</a></td><td>5</td><td><a href="families/arbitrage.md">Arbitrage</a></td><td>5</td></tr>
<tr><td><a href="rare/event.md">Event dependency</a></td><td>3</td><td></td><td></td></tr>
<tr><td><a href="rare/computational_complexity.md">Computation</a></td><td>2</td><td></td><td></td></tr>
<tr><td><a href="rare/one_actor.md">One actor</a></td><td>2</td><td></td><td></td></tr>
<tr><td><a href="rare/regime.md">Regime</a></td><td>2</td><td></td><td></td></tr>
<tr><td><a href="rare/seasonality.md">Seasonality</a></td><td>1</td><td></td><td></td></tr>
</table>

[By year](papers/README.md) · [The data](data/papers.csv) · [Changes](CHANGELOG.md)

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/grid-dark.svg">
  <img src="assets/grid-light.svg" alt="Papers by strategy family and by what makes them rare" width="604">
</picture>

## The data

`data/papers.csv`, one row a paper. Columns are only ever added, never renamed or removed.

<table>
<tr><th align="left" width="250">Column</th><th align="left" width="750">Meaning</th></tr>
<tr><td><code>link</code></td><td>The original, at its publisher or repository</td></tr>
<tr><td><code>title</code></td><td>The paper's title, as its record gives it</td></tr>
<tr><td><code>year</code></td><td>The year the paper became public</td></tr>
<tr><td><code>asset_class</code></td><td>The class of the asset the paper studies, one of eleven, or <code>other</code>. Empty where none is named</td></tr>
<tr><td><code>family</code></td><td>The strategy family the paper belongs to, one of 23. Empty where it has none</td></tr>
<tr><td><code>rare_by</code></td><td>What makes the paper rare: one of 17 reasons, by its key. Two reasons are joined by a bar</td></tr>
<tr><td><code>why</code></td><td>Why the paper is rare, in our own words</td></tr>
<tr><td><code>added</code></td><td>The month the paper came onto this list</td></tr>
</table>

Also in `data/`: the name of every key (`labels.csv`), each paper's page (`pages.csv`), the checksums (`SHA256SUMS`).

## How the list is made

A paper is listed when few other papers in its asset class are like it, the reason is one of a fixed list of 17, and its abstract shows it. A paper under a year old waits.

- Not a ranking and not a test: rare says nothing about whether a strategy works.
- Tags may be wrong. To correct one, open an issue.
- No abstracts and no authors' names: the link leads to the paper.
- Not affiliated with the authors or publishers of the papers.
- Published research, described: no signals, no weights, no investment advice.

## Licence and citing

<table>
<tr><td width="250">Licence</td><td width="750">CC BY 4.0, © MarketGraphs Ltd. Use it for anything, commercial use included, and pass it on, with the credit given under How to cite. The licence covers our tags, our selection and our words. Titles, links and years are facts.</td></tr>
<tr><td>How to cite</td><td>Fedotenkov, Aleksei. (2026). Rare academic trading-strategy papers (v2026.12) [Data set]. MarketGraphs Ltd. https://doi.org/10.5281/zenodo.25160842</td></tr>
<tr><td>Authors and rights holders</td><td>To have a paper's page corrected or removed, write to alex@market-graphs.com. Authors, publishers and any other holder of rights are answered within one month. A removed paper leaves the live list and every later version. Versions already published stay in the archives.</td></tr>
<tr><td>The library</td><td>The current library, with how each paper read in full works: <a href="https://market-graphs.com/praxis">https://market-graphs.com/praxis</a></td></tr>
</table>

v2026.12, built 2026-12-13, 59 papers. Keywords: quantitative finance, quant, systematic trading, trading strategies, algorithmic trading, factor investing, market anomalies, asset pricing, academic papers, research papers, equities, dataset.
