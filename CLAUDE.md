# Delivery Engine

A grocery delivery simulation written in Python. The core logic is written by
hand as a learning project, so AI assistance is limited to the scope below.

## Scope

- Do not create or modify files in `world/` or `grocery/`.
- Write tests in `tests/` only when asked.
- Do not propose next steps unless asked.

## Testing

- Write tests against the intended rules, not the current behaviour of the code.
- Ask for the rule if it is unclear. Do not infer it from the implementation.
- When a test fails, report the cause. Do not change the code or the test to
  make it pass.

## Architecture

- `world/` generates customer orders and holds the hidden demand settings.
- `grocery/` decides deliveries using only the orders it receives.
- `grocery/` must never import from `world/`.

## Commands

| Task | Command |
|---|---|
| Run the customer simulation | `python world/customer.py` |
| Run the tests | `python -m pytest` |