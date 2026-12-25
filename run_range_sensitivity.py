"""Run a deterministic link-range sensitivity grid over water, power and noise."""
from __future__ import annotations

import json
from pathlib import Path
from statistics import mean

from range_analysis import max_distance_for_ber


def run_sensitivity(
    waters=("clear", "coastal", "turbid"),
    powers=(0.005, 0.01, 0.02),
    noises=(1e-7, 1e-6, 1e-5),
    *,
    target_ber=1e-6,
    search_high_m=200.0,
):
    if not waters or not powers or not noises:
        raise ValueError("water, power and noise grids must be non-empty")
    rows = []
    for water in waters:
        for power in powers:
            for noise in noises:
                distance = max_distance_for_ber(
                    tx_power_w=power, water=water, noise_power_w=noise,
                    max_ber=target_ber, search_high_m=search_high_m,
                )
                rows.append({
                    "water": water, "tx_power_w": power, "noise_power_w": noise,
                    "target_ber": target_ber, "max_distance_m": distance,
                })
    summary = {}
    for water in waters:
        values = [row["max_distance_m"] for row in rows if row["water"] == water]
        summary[water] = {
            "mean_range_m": mean(values),
            "min_range_m": min(values),
            "max_range_m": max(values),
            "conditions": len(values),
        }
    return {
        "protocol": {
            "water_presets": list(waters), "transmit_power_w": list(powers),
            "noise_power_w": list(noises), "target_ber": target_ber,
            "search_high_m": search_high_m,
            "model": "Beer-Lambert attenuation and illustrative Gaussian OOK BER",
        },
        "summary": summary,
        "conditions": rows,
        "limitations": [
            "toy link budget; no beam geometry, scattering separation or ambient light model",
            "water presets are illustrative attenuation constants, not site measurements",
            "no hardware calibration or measured underwater channel",
            "range sensitivity is conditional on the declared grid and BER approximation",
        ],
    }


if __name__ == "__main__":
    result = run_sensitivity()
    output = Path("results/range_sensitivity.json")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps(result["summary"], indent=2, sort_keys=True))
