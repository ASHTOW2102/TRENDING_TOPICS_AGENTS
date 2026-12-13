# RansomwareThreatLevelAssessor

Assesses ransomware threat level for a network based on known indicator-of-compromise matches and backup readiness.

## Usage

```python
from agent import assess

result = assess({...})
```

## Tests

```bash
python -m unittest discover -s tests
```
