# When sleep current stops dominating

A sensor draws 20 mA for 50 ms every 10 seconds. It sleeps for 9.95 seconds. Would cutting sleep current from 10 µA to 1 µA double runtime?

## Python sweep

```python
from math import exp, log, pi, sqrt, isclose

print("sleep µA  |  output (µA)")
readings = []
for x in [100, 50, 10, 1]:
    value = (20000*0.05+x*9.95)/10
    readings.append(value)
    print(f"{x:10g}  |  {value:.5f}")

assert isclose(readings[2], 109.95, rel_tol=0.0001)
```

## Interpret the measurement

Active time alone contributes 100 µA on average. Going from 109.95 to 100.995 µA gives about 9% more ideal runtime. Halve active duration and recalculate. Ignore conversion losses and self-discharge.

[Explore the battery life calculator lesson on OhmYard](https://ohmyard.com/battery-life-calculator). Compare trends if the interactive model uses different values.

[All experiments](README.md)
