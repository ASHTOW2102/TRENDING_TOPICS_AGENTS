# DeepfakeElectionRiskAssessor

Flags how risky a piece of election-related media content is based on synthetic-media detection score, how close voting day is, and reach.

## Usage

```python
from agent import assess

result = assess({...})
```

## Tests

```bash
python -m unittest discover -s tests
```
