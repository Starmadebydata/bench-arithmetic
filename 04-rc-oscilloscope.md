# Reading a time constant from a step

Start with a discharged 100 nF capacitor. Apply a 3.3 V step through 10 kΩ. When should the trace cross 63.2% of its final level?

## Python sweep

```python
from math import exp, log, pi, sqrt, isclose

print("time ms  |  output (V)")
readings = []
for x in [0, 0.5, 1, 5]:
    value = 3.3*(1-exp(-x/1.0))
    readings.append(value)
    print(f"{x:10g}  |  {value:.5f}")

assert isclose(readings[2], 2.085998, rel_tol=0.0001)
```

## Interpret the measurement

RC is 1 ms. After five time constants the remaining error is about 22 mV. Double the resistance and predict the horizontal shift at the same voltage. Assume an ideal step and high impedance probe.

[Explore the rc oscilloscope lesson on OhmYard](https://ohmyard.com/rc-oscilloscope). Compare trends if the interactive model uses different values.

[All experiments](README.md)
