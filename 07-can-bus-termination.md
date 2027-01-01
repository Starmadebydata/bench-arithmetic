# What a third terminator does

Model an unpowered differential pair with identical 120 Ω resistors across the same two nodes. Predict the resistance between wires as branches are added.

## Python sweep

```python
from math import exp, log, pi, sqrt, isclose

print("branches  |  output (Ω)")
readings = []
for x in [1, 2, 3, 4]:
    value = 120/x
    readings.append(value)
    print(f"{x:10g}  |  {value:.5f}")

assert isclose(readings[2], 40, rel_tol=0.0001)
```

## Interpret the measurement

Every branch adds conductance. Three give 40 Ω. Move both resistors to the same end in the two-branch model. The meter still reads 60 Ω. A DC check cannot establish physical placement or waveform quality.

[Explore the can bus termination lesson on OhmYard](https://ohmyard.com/can-bus-termination). Compare trends if the interactive model uses different values.

[All experiments](README.md)
