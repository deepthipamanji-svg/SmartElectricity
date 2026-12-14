"""Explainable anomaly screening. Flags are leads for human review, never proof of theft."""
from statistics import median

def analyze_reading(reading):
    history = list(reading.meter.readings.exclude(pk=reading.pk).order_by("-reading_date")[:12])
    reasons = []
    baseline = median([float(x.units) for x in history]) if len(history) >= 3 else None
    current = float(reading.units)
    if current < 0:
        reasons.append("Negative consumption value; verify meter entry.")
    if baseline is not None and baseline > 0 and current > baseline * 2.5:
        reasons.append(f"Consumption is more than 2.5× recent median ({baseline:.1f} kWh).")
    if baseline is not None and baseline > 0 and current < baseline * 0.15:
        reasons.append(f"Consumption is unusually low compared with recent median ({baseline:.1f} kWh).")
    if float(reading.previous_units) > 0 and current > float(reading.previous_units) * 3:
        reasons.append("Large change compared with the previous recorded value; verify the reading.")
    if not reasons:
        return None
    return {"score": min(0.99, 0.55 + 0.1 * len(reasons)), "reason": " ".join(reasons)}
