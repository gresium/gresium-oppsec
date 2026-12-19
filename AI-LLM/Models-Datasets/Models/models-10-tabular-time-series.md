# Models 10 — Tabular and Time Series Models

Part of [Resources for Models](resources-for-models.md).

For tables, gradient-boosted trees (XGBoost, LightGBM, CatBoost) are still the default, and tabular foundation models like TabPFN now beat them on small to medium datasets without tuning. For forecasting, Chronos-2, TiRex-2 and Toto 2.0 are the strongest Apache-2.0 time series models; the top-scoring TimesFM 3.0 is research-only. Always compare against a simple baseline first.

## Tabular (rows and columns)

| Model / library | Maker | Best for | License | Notes |
| --- | --- | --- | --- | --- |
| [XGBoost](https://github.com/dmlc/xgboost), [LightGBM](https://github.com/microsoft/LightGBM), [CatBoost](https://github.com/catboost/catboost) | Community / Microsoft / Yandex | Default for any tabular task | Apache-2.0 / MIT / Apache-2.0 | Fast on CPU, handle millions of rows |
| [TabPFN v2](https://github.com/PriorLabs/TabPFN) | Prior Labs | Up to 10K rows, 500 features | Prior Labs License (commercial use with attribution) | Predicts in one forward pass, no tuning; published in Nature 2025 |
| [TabPFN-2.5](https://docs.priorlabs.ai/models) | Prior Labs | Up to 50K rows, 2,000 features | TABPFN-2.5 License (non-commercial; needs a token) | 100% win rate vs. default XGBoost on small/medium classification in its paper |
| TabICL / TabICLv2 | INRIA and partners | Larger tables (scales towards millions of rows) | Check card | Open alternative to TabPFN; v2 released Feb 2026 |
| [AutoGluon](https://github.com/autogluon/autogluon) | Amazon | AutoML: trees, neural nets and foundation models in one call | Apache-2.0 | Easiest strong baseline for Kaggle-style problems |

Benchmark to check: TabArena (used in the TabPFN-2.5 paper).

## Time series forecasting (foundation models)

| Model | Maker | Size | License | Notes |
| --- | --- | --- | --- | --- |
| [Chronos-2](https://huggingface.co/amazon) | Amazon | Up to ≈120M | Apache-2.0 | Most downloaded (≈22.7M downloads in 30 days to Oct 2026); covariates; 21 quantiles incl. P99 |
| TiRex-2 | NXAI | Small (xLSTM) | Apache-2.0 | Constant cost per new data point, good for streaming; first TiRex had a restrictive license |
| Toto 2.0 | Datadog | 4M–2.5B | Apache-2.0 | Released May 2026; trained on ≈2T observability data points |
| t0-gamma | The Forecasting Company | — | Apache-2.0 | New in 2026 |
| [TimesFM 2.5](https://github.com/google-research/timesfm) | Google | 200M, 16K context | Apache-2.0 | Older version you can use commercially |
| TimesFM 3.0 | Google | 330M | Research only (production via BigQuery) | Best GIFT-Eval scores, released 31 Aug 2026 |
| Moirai 2.0 | Salesforce | — | Non-commercial | Handles any number of variables |
| Timestral | Mistral AI | — | Free under $20M monthly revenue | Released 2026 |

Benchmarks: [GIFT-Eval](https://huggingface.co/spaces/Salesforce/GIFT-Eval) and fev-bench. Libraries: [statsforecast](https://github.com/Nixtla/statsforecast) (AutoETS / AutoARIMA baselines), [AutoGluon-TimeSeries](https://auto.gluon.ai), [sktime](https://github.com/sktime/sktime).

**For trading data:** these models are trained on general series (sales, sensors, traffic). Price returns are close to random, so a good GIFT-Eval score says nothing about trading edge; test any model with walk-forward backtests including fees and slippage, and against a naive baseline.

Sources: [Time series foundation models compared, Oct 2026 (Pasquale Pillitteri)](https://pasqualepillitteri.it/en/news/26634/time-series-ai-compared-timesfm-chronos-timestral), [Best open-weight time series models 2026 (Presenc)](https://presenc.ai/research/best-open-weight-time-series-models-2026), [TimesFM vs Chronos vs Moirai (Beri)](https://www.beri.net/article/timesfm-vs-chronos-vs-moirai-time-series-foundation-model-licence-bigquery-sagemaker-cost-2026), [TabPFN-2.5 paper](https://arxiv.org/pdf/2511.08667), [Prior Labs model licenses](https://docs.priorlabs.ai/models).

---

<div align="center">

**Author / Gresa Hisa**

</div>
