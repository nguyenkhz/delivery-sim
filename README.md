# Delivery Engine

## Overview

A simulation of a grocery logistics company. One grocery store supplies five customers with two trucks, and the program decides how the deliveries are made.

## Key question

Can a grocery store use machine learning to predict what its customers will order, and use those predictions to earn more while keeping them happy?

## Status

- [x] Project setup
- [x] Customer demand: which days they order, and how many boxes
- [x] Relationship scores and reorders
- [x] Automatic tests for the customer rules
- [ ] Thin slice: a simple version that runs from start to finish
- [ ] Late fees
- [ ] Routes and traffic
- [ ] Demand prediction
- [ ] API between the world and the store
- [ ] Database
- [ ] Streamlit dashboard
- [ ] AI assistant
- [ ] Running online

## Results

Pending.

## How it works

Pending.

## Key decisions

Pending.

## Stack

[![Python 3.14](https://img.shields.io/badge/Python-3.14-3776AB?logo=python&logoColor=white)](https://docs.python.org/3.14/)
[![pytest](https://img.shields.io/badge/pytest-9.2-0A9EDC?logo=pytest&logoColor=white)](https://docs.pytest.org/)

## How to run it

These commands are for Linux, macOS or WSL.

```bash
git clone https://github.com/nguyenkhz/delivery-sim.git
cd delivery-sim
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Print one week of customer orders:

```bash
python world/customer.py
```

Run the tests:

```bash
python -m pytest
```

## What broke and what I learned

Pending.

## Roadmap

Pending.