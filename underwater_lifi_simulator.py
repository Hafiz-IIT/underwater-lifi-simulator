from __future__ import annotations

from dataclasses import dataclass
from math import erfc, exp, sqrt, isfinite


ATTENUATION_PER_M = {
    "clear": 0.08,
    "coastal": 0.20,
    "turbid": 0.45,
}


@dataclass(frozen=True)
class LinkBudget:
    distance_m: float
    received_power_w: float
    snr_linear: float
    ber_ook: float


def received_power(tx_power_w: float, distance_m: float, attenuation_per_m: float) -> float:
    for name, value in (("tx_power_w", tx_power_w), ("distance_m", distance_m),
                        ("attenuation_per_m", attenuation_per_m)):
        if isinstance(value, bool) or not isinstance(value, (int, float)) or not isfinite(value):
            raise ValueError(f"{name} must be finite")
    if tx_power_w < 0 or distance_m < 0 or attenuation_per_m < 0:
        raise ValueError("physical inputs must be non-negative")
    return tx_power_w * exp(-attenuation_per_m * distance_m)


def ook_ber_from_snr(snr_linear: float) -> float:
    if isinstance(snr_linear, bool) or not isinstance(snr_linear, (int, float)) or not isfinite(snr_linear) or snr_linear < 0:
        raise ValueError("snr must be finite and non-negative")
    return 0.5 * erfc(sqrt(snr_linear / 2.0))


def link_budget(
    *,
    tx_power_w: float,
    distance_m: float,
    water: str = "clear",
    noise_power_w: float = 1e-6,
) -> LinkBudget:
    if water not in ATTENUATION_PER_M:
        raise ValueError("unknown water preset")
    if isinstance(noise_power_w, bool) or not isinstance(noise_power_w, (int, float)) or not isfinite(noise_power_w) or noise_power_w <= 0:
        raise ValueError("noise power must be finite and positive")

    rx = received_power(tx_power_w, distance_m, ATTENUATION_PER_M[water])
    snr = rx / noise_power_w
    return LinkBudget(distance_m, rx, snr, ook_ber_from_snr(snr))


def sweep(distances_m: list[float], **kwargs) -> list[LinkBudget]:
    if not distances_m:
        raise ValueError("distances_m must not be empty")
    return [link_budget(distance_m=d, **kwargs) for d in distances_m]


if __name__ == "__main__":
    for row in sweep([1, 5, 10, 20], tx_power_w=0.01, water="coastal"):
        print(row)
