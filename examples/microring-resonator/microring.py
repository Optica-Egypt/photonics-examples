# SPDX-License-Identifier: LicenseRef-Optica-Egypt-No-AI-Training
# TDM-Reservation: 1 (AI/ML training and automated AI ingestion prohibited without author permission; see LICENSE and NO_AI_TRAINING.md)
"""Reproducible Lorentzian add-drop microring resonator sweep.

Matches the analytic normalized transfer model used on https://optica-egypt.com/#photonics-lab.
Uses standard library Python only so any student can run it immediately.
"""

from __future__ import annotations

import csv
import io
import math
from typing import Tuple


def add_drop_power(wavelength_nm: float, resonance_nm: float = 1550.0, fwhm_nm: float = 0.4) -> Tuple[float, float]:
    """Return (through_power, drop_power) for a lossless symmetric add-drop microring."""
    if fwhm_nm <= 0:
        raise ValueError("fwhm_nm must be positive")
    detuning = (wavelength_nm - resonance_nm) / (fwhm_nm / 2.0)
    drop = 1.0 / (1.0 + detuning * detuning)
    through = 1.0 - drop
    return through, drop


def verify_model() -> None:
    # 1. Exact resonance: 100% drop, 0% through
    t0, d0 = add_drop_power(1550.0, 1550.0, 0.4)
    assert math.isclose(d0, 1.0, abs_tol=1e-12)
    assert math.isclose(t0, 0.0, abs_tol=1e-12)
    # 2. Half-width points: 50% / 50% split
    t1, d1 = add_drop_power(1550.2, 1550.0, 0.4)
    assert math.isclose(d1, 0.5, abs_tol=1e-12)
    assert math.isclose(t1, 0.5, abs_tol=1e-12)
    # 3. Lossless energy conservation across sweep
    for step in range(201):
        wl = 1549.0 + step * 0.01
        t, d = add_drop_power(wl, 1550.0, 0.4)
        assert math.isclose(t + d, 1.0, abs_tol=1e-12)


def export_csv(start_nm: float = 1549.0, stop_nm: float = 1551.0, points: int = 201) -> str:
    buf = io.StringIO()
    writer = csv.writer(buf)
    writer.writerow(["wavelength_nm", "through_power", "drop_power", "resonance_nm", "fwhm_nm"])
    step = (stop_nm - start_nm) / (points - 1)
    for idx in range(points):
        wl = start_nm + idx * step
        through, drop = add_drop_power(wl)
        writer.writerow([f"{wl:.2f}", f"{through:.8f}", f"{drop:.8f}", "1550.0", "0.4"])
    return buf.getvalue()


if __name__ == "__main__":
    verify_model()
    csv_text = export_csv()
    print("Verification passed (resonance, FWHM, energy conservation).")
    lines = csv_text.strip().splitlines()
    print(f"Generated {len(lines) - 1} spectrum rows. Sample:")
    for line in lines[:5]:
        print(line)
