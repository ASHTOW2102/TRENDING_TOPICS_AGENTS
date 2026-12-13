# AIContentSlopDetectionAssessor

Assesses how much a content feed is being flooded by low-effort, mass-produced AI-generated content ('AI slop') based on originality and publishing-velocity signals.

## Usage

```python
from agent import assess

result = assess({...})
```

## Tests

```bash
python -m unittest discover -s tests
```
