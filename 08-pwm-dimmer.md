# Average voltage can mislead a power estimate

Drive an ideal 100 Ω load with 0 V and 5 V pulses. At 25% duty compare heating with power calculated from average voltage.

## Python sweep

```python
from math import exp, log, pi, sqrt, isclose

print("duty %  |  output (mW)")
readings = []
for x in [10, 25, 50, 100]:
    value = 1000*(5**2/100)*x/100
    readings.append(value)
    print(f"{x:10g}  |  {value:.5f}")

assert isclose(readings[2], 125, rel_tol=0.0001)
```

## Interpret the measurement

The high interval dissipates 250 mW. At 25% duty the average is 62.5 mW. Squaring the mean voltage gives only 15.625 mW into 100 Ω. Repeat with RMS voltage. Assume a purely resistive load.

[Explore the pwm dimmer lesson on OhmYard](https://ohmyard.com/pwm-dimmer). Compare trends if the interactive model uses different values.

[All experiments](README.md)
