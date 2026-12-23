# DEX Trading Anomaly Detection

## Overview

A machine learning application designed to identify unusual trading activity within the WETH/USDC Uniswap v3 liquidity pool on Ethereum Mainnet.

The project investigates statistical and machine learning approaches to detecting anomalous trading behaviour across five-minute intervals.

## Objectives

- Analyse historical decentralised exchange trading activity.
- Engineer features describing trading behaviour.
- Develop statistical anomaly detection baselines.
- Investigate unsupervised machine learning approaches.
- Evaluate and compare detection methods.
- Build a reusable machine learning inference pipeline.
- Expose anomaly detection functionality through FastAPI.

## Data Source

Historical Uniswap v3 swap data stored in PostgreSQL.

Initial dataset:
- Trading pair: WETH/USDC
- Network: Ethereum Mainnet
- Fee tier: 0.05%
- Records: Approximately 50,001 swaps
- Coverage: December 2025 – December 2026

## Technology Stack

- Python
- Pandas
- NumPy
- Scikit-learn
- PostgreSQL
- SQLAlchemy
- Jupyter
- FastAPI
- Pytest

## Project Structure

```text
dex-anomaly-detection/
├── notebooks/
├── src/
│   ├── data/
│   ├── features/
│   ├── detection/
│   └── api/
├── models/
├── tests/
├── requirements.txt
├── .gitignore
└── README.md
```

## Development Status

Currently in initial development.

## Future Development

The project will progress through exploratory data analysis, aggregation, feature engineering, statistical detection, machine learning development, evaluation, production pipeline development and API implementation.