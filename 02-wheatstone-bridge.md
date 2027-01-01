# Finding millivolts on a large offset

Make two equal dividers across 5 V with four 1 kΩ resistors. Change only the lower right resistor. Predict the sign of right midpoint minus left.

## Python sweep

```python
from math import exp, log, pi, sqrt, isclose

print("lower right Ω  |  output (mV)")
readings = []
for x in [990, 1000, 1010, 1020]:
    value = 5000*(x/(1000+x)-0.5)
    readings.append(value)
    print(f"{x:10g}  |  {value:.5f}")

assert isclose(readings[2], 12.43781, rel_tol=0.0001)
```

## Interpret the measurement

Both nodes sit near 2.5 V. Subtracting them reveals about 12.4 mV for a 1% change. Swap probe leads and check which quantity changes sign. Assume negligible input current.

[Explore the wheatstone bridge lesson on OhmYard](https://ohmyard.com/wheatstone-bridge). Compare trends if the interactive model uses different values.

[All experiments](README.md)
