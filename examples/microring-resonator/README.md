# Symmetric Add-Drop Microring Resonator

A minimal, reproducible Lorentzian transfer model for a lossless symmetric add-drop microring resonator.

## Model and Assumptions

- Normalized power transfer at wavelength `lambda` (in `nm`) around resonance `lambda_0` (`1550.0 nm`) with full-width at half-maximum `FWHM` (`0.4 nm`):
  - `drop = 1 / (1 + ((lambda - lambda_0) / (FWHM / 2))^2)`
  - `through = 1 - drop`
- Assumes lossless coupling and single isolated resonance over the sweep window (`1549.0 nm` to `1551.0 nm`, 201 points).

## Requirements

- Python 3 (standard library only; no third-party packages required).

## Run

```bash
python3 examples/microring-resonator/microring.py
```

## Verification Checks

The script automatically asserts:

1. **Exact resonance (`1550.0 nm`)**: `drop = 1.0`, `through = 0.0`.
2. **Half-width point (`1550.2 nm`)**: `drop = 0.5`, `through = 0.5`.
3. **Energy conservation**: `through + drop = 1.0` across all 201 sweep points (tolerance `1e-12`).

Compare the generated CSV spectrum against the [Optica Egypt interactive microring lab](https://optica-egypt.com/#photonics-lab).
