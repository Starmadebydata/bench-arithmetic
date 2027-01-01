# One resistor and two LED colors

Place a forward biased LED and 330 Ω in series across 5 V. Sweep the assumed forward voltage. Which case heats the resistor most?

## Python sweep

```python
from math import exp, log, pi, sqrt, isclose

print("forward V  |  output (mA)")
readings = []
for x in [1.8, 2.1, 3, 3.3]:
    value = 1000*(5-x)/330
    readings.append(value)
    print(f"{x:10g}  |  {value:.5f}")

assert isclose(readings[2], 6.06061, rel_tol=0.0001)
```

## Interpret the measurement

At 1.8 V the resistor takes 3.2 V and dissipates 3.2²/330, about 31 mW. A real LED has a curved current versus voltage characteristic. Repeat with the drop near the intended operating current.

[Explore the led resistor calculator lesson on OhmYard](https://ohmyard.com/led-resistor-calculator). Compare trends if the interactive model uses different values.

[All experiments](README.md)
