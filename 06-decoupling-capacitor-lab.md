# The first microsecond of a load step

An ideal capacitor supplies a 40 mA deficit for 1 µs. Predict the voltage loss before the regulator catches up.

## Python sweep

```python
from math import exp, log, pi, sqrt, isclose

print("capacitance µF  |  output (mV)")
readings = []
for x in [0.1, 1, 4.7, 10]:
    value = 40/x
    readings.append(value)
    print(f"{x:10g}  |  {value:.5f}")

assert isclose(readings[2], 8.51064, rel_tol=0.0001)
```

## Interpret the measurement

Charge lost is 40 nC. Divide by capacitance to find ramp amplitude. A 50 mΩ series resistance adds an immediate 2 mV step. Distinguish that step from the ramp on a scope trace. This model omits inductance.

[Explore the decoupling capacitor lab lesson on OhmYard](https://ohmyard.com/decoupling-capacitor-lab). Compare trends if the interactive model uses different values.

[All experiments](README.md)
