# Evaluation

## Question
How do distance, turbidity and noise change the feasible operating region of a simplified underwater optical link?

## Metrics
- Received power
- SNR
- BER
- Estimated usable range
- Sensitivity to attenuation/noise

## Falsification
- Power increases with distance.
- Turbid water outperforms clear water under identical parameters without explanation.
- Lower SNR produces lower BER.


## Executed range sensitivity grid

`run_range_sensitivity.py` evaluates the maximum distance meeting a declared OOK BER threshold across clear, coastal and turbid attenuation presets, three transmit-power values and three noise-power values. The CI workflow runs and archives the complete 27-condition grid. This is a deterministic sensitivity analysis of the stated toy model, not a measured underwater optical channel or a validated physical link budget.
