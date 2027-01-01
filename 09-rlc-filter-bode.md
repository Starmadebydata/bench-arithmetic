# Moving a resonance by one octave

Hold a series inductor at 10 mH and vary capacitance. At what frequency do reactances cancel? Observe current with fixed series resistance.

## Python sweep

```python
from math import exp, log, pi, sqrt, isclose

print("capacitance nF  |  output (Hz)")
readings = []
for x in [25, 50, 100, 400]:
    value = 1/(2*pi*sqrt(0.01*x*1e-9))
    readings.append(value)
    print(f"{x:10g}  |  {value:.5f}")

assert isclose(readings[2], 5032.92121, rel_tol=0.0001)
```

## Interpret the measurement

Quadrupling C halves frequency. At 100 nF the current peaks near 5.03 kHz. Increase resistance and compare peak width. Voltage across the capacitor can peak at a different frequency.

[Explore the rlc filter bode lesson on OhmYard](https://ohmyard.com/rlc-filter-bode). Compare trends if the interactive model uses different values.

[All experiments](README.md)
