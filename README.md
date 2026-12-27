# QuoteLens — crypto spread comparison lab

An original portfolio demo that compares supplied exchange quotes using decimal arithmetic. The interactive dashboard loads synthetic sample prices and displays fee-adjusted spreads. No live exchange integration, real funds, trading, or investment advice.

## Run
Python 3.11+:
```sh
python -m venv .venv
# activate .venv for your shell
pip install -r requirements.txt
uvicorn app:app --reload
python -m unittest discover -s tests -v
```
Open http://localhost:8000. Interactive API docs: /docs.

POST /api/scan with quotes (exchange, symbol, bid, ask, fee_bps, timezone-aware at) and quantity. The scanner rejects invalid input, ignores stale or future quotes and prevents cross-symbol comparisons. Prices are USD for the sample. The fee model assumes both fees are quoted in settlement currency, and does not model order-book depth, withdrawal costs or execution.

AI-assisted portfolio starter. Review and extend the demo before production use.

## Continuous integration

[![CI](https://github.com/may786/crypto-arbitrage-scanner/actions/workflows/ci.yml/badge.svg)](https://github.com/may786/crypto-arbitrage-scanner/actions/workflows/ci.yml)

The GitHub Actions workflow is configured for pushes, pull requests and manual runs. To reproduce the automated verification locally after satisfying the setup prerequisites:

```sh
python -m unittest discover -s tests -v
```

A configured workflow is not evidence that a run succeeded; check the Actions tab for the latest result. This repository is a portfolio demonstration, not a production deployment.
