# Starter Good-First-Issue Prompts

Create these five issues on `Optica-Egypt/photonics-examples` with labels `good first issue` and `help wanted`:

1. **Step-index fiber numerical aperture and acceptance angle (Python)**
   Compute `NA`, critical angle, and maximum axial ray angle from core/cladding indices (`n1=1.48`, `n2=1.44`) and compare against the interactive fiber model on `optica-egypt.com/?model=optical-comm#research-explorer`.
2. **Fabry-Perot laser cavity longitudinal modes (Python)**
   Calculate mode spacing and resonant cavity lengths for modes `m=2..6` at `532 nm`, with unit tests checking `2L = m * lambda`.
3. **Parameterized waveguide bend layout (gdsfactory + KLayout)**
   Add a minimal script generating a single-mode silicon waveguide Euler bend, saving a GDS file preview image, and documenting `gdsfactory` version.
4. **Silicon strip waveguide TE/TM mode solver (Femwell)**
   Compute effective index vs waveguide width at `1550 nm` and check convergence against two mesh densities.
5. **2D directional coupler power splitting (Meep FDTD)**
   Simulate coupling length for a symmetric 2D slab coupler and document resolution, PML thickness, and runtime.
