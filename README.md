# Auto Pricing & Risk Lab

Estimates what an auto insurance policy should cost, using probability models
for how often drivers of varying attributes claim, how much each claim costs
and how each attribute affects the cost.

**Status:** In progress. The data loader works; the models come next.

## Results 
None yet, stay tuned.

## Data

French motor insurance policies (freMTPL2), from OpenML:

- [Policies and claim counts](https://www.openml.org/d/41214): about 678,000 policies
- [Claim amounts](https://www.openml.org/d/41215): about 26,600 claims

The data is not stored in this repo. The command below downloads it.

## How to run

Install [uv](https://docs.astral.sh/uv), then run this in the project folder:

```
uv run python -m auto_pricing_lab.load_data
```

It prints the number of rows and columns in each table.

## Project structure
- `src/auto_pricing_lab/`: the project's code
- `load_data.py`: downloads the data and loads it as tables
- `notebooks/`: data exploration
- `tests/`: automated checks (coming soon)
- `pyproject.toml`: the packages this project needs

## Limitations

## License