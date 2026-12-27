# Good First Contributions

Welcome! Pick an open `good first issue` on [`Optica-Egypt/photonics-examples`](https://github.com/Optica-Egypt/photonics-examples/issues?q=is%3Aissue+is%3Aopen+label%3A%22good+first+issue%22), fork the repository, add your example under `examples/<topic>/`, include a short README with units and a verification check, and open a pull request.

## Academic Integrity (No AI on Small Problems)

Every active starter issue below carries the `no-ai` label. Do not use generative AI tools to write the code, derivation, tests, or pull request explanation. Automated screening (`AI Policy Check`) and human maintainer walkthroughs enforce the [AI Usage and Academic Integrity Policy](https://github.com/Optica-Egypt/.github/blob/main/AI_USAGE_POLICY.md).

## Active Starter Issues

1. **Fabry-Perot cavity transmission spectrum (Python)**
   Compute and verify the Airy transmission spectrum of a lossless symmetric Fabry-Perot cavity, checking peak transmission `T = 1`, free spectral range (FSR), and finesse against analytic formulas.
2. **2x2 MMI coupler layout notebook (gdsfactory + KLayout)**
   Build a parametric 2x2 multimode interference coupler using generic layers only (no proprietary foundry PDK files) and print port spacing, core width, and bend radius checks.
3. **Step-index optical fiber V-number and mode cutoff calculator (Python)**
   Calculate numerical aperture, normalized frequency (V-number), and single-mode cutoff wavelength, checking `V < 2.4048` on standard telecom parameters (for example 1550 nm).

## Additional Vetted Starter Ideas

Want to propose a new example? Open a **New Photonics Example Proposal** issue using the repository template.

1. **Parameterized waveguide bend layout (gdsfactory + KLayout)**
   Generate a single-mode silicon waveguide Euler bend, save a preview image, and document the `gdsfactory` version and minimum bend radius.
2. **Silicon strip waveguide TE/TM mode solver (Femwell)**
   Compute effective index versus waveguide width at `1550 nm` and check convergence across two mesh densities.
3. **2D directional coupler power splitting (Meep FDTD)**
   Simulate coupling length for a symmetric 2D slab coupler and document resolution, PML thickness, and runtime.
