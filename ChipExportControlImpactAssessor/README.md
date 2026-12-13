# ChipExportControlImpactAssessor

Assesses how exposed a hardware roadmap is to chip export-control tightening, based on restricted-origin share and available buffer stock.

## Usage

```python
from agent import assess

result = assess({...})
```

## Tests

```bash
python -m unittest discover -s tests
```
