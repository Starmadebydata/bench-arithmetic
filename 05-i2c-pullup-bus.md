# Two pull-ups on one bus

Release an open drain line with 200 pF capacitance. Compare one 4.7 kΩ pull-up with two in parallel. Measure from 30% to 70% of supply.

## Python sweep

```python
from math import exp, log, pi, sqrt, isclose

print("equivalent kΩ  |  output (ns)")
readings = []
for x in [10, 4.7, 2.35, 1]:
    value = log(0.7/0.3)*x*200
    readings.append(value)
    print(f"{x:10g}  |  {value:.5f}")

assert isclose(readings[2], 398.23, rel_tol=0.0001)
```

## Interpret the measurement

Subtract the two RC crossing times. Two equal pull-ups halve the interval and approximately double the low-state current. Add 100 pF and check whether the speed advantage survives.

[Explore the i2c pullup bus lesson on OhmYard](https://ohmyard.com/i2c-pullup-bus). Compare trends if the interactive model uses different values.

[All experiments](README.md)
