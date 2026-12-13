# Ad Market Research - agent card

Type: **illustrative** (a described system with synthetic output; no workflow or scripts in this folder yet).

## Purpose

Market-wide research of Meta ads: every relevant brand in one country read creative by creative, a cross-brand summary, a comparison with the same market abroad, and a playbook of plays a home brand can test.

## Files

| File | Use it to |
|---|---|
| `README.md` | Understand the problem, the pipeline, the stack, the lessons and the result |
| `example-output.md` | See the shape of each output layer on synthetic data |

## How to run

Nothing runs from this folder yet. The pipeline is described in `README.md`. A workflow export, if added later, goes in only via `scripts/export-workflow.py`.

## Inputs and outputs

- In: a brand list per country (name + Ad Library page ID), a home market and a reference market.
- Out: market summary, brand teardowns, region comparison, a playbook of 5 plays.

## Invariants

- No industry is named or implied: no sector terms, products, regulators or offer types that point to one industry.
- No real brand, client or market snapshot appears. Examples are synthetic and labelled as such.
- Numbers in `README.md` describe the build (brand counts, run time, cost), never a client's results.
- Every cross-region play carries a local check line.
