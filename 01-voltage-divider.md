# When the probe changes the answer

Put two 47 kΩ resistors across 3.3 V. How much does a 100 kΩ input change the midpoint reading compared with a 10 MΩ meter?

## Python sweep

```python
from math import exp, log, pi, sqrt, isclose

print("input kΩ  |  output (V)")
readings = []
for x in [10000, 1000, 100, 47]:
    value = 3.3/(2+47/x)
    readings.append(value)
    print(f"{x:10g}  |  {value:.5f}")

assert isclose(readings[2], 1.33603, rel_tol=0.0001)
```

## Interpret the measurement

The meter shunts the lower arm. The midpoint has 23.5 kΩ source resistance, so the 100 kΩ input keeps only 100/123.5 of the unloaded 1.65 V. Scale both arms down by ten. What happens to idle current?

[Explore the voltage divider lesson on OhmYard](https://ohmyard.com/voltage-divider). Compare trends if the interactive model uses different values.

[All experiments](README.md)
