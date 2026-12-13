# AIRegulationComplianceTracker

Tracks how close an AI deployment is to breaching active AI-regulation deadlines (EU AI Act style tiers) based on risk tier and days left to the next compliance milestone.

## Usage

```python
from agent import assess

result = assess({...})
```

## Tests

```bash
python -m unittest discover -s tests
```
