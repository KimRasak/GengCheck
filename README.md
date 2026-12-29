# curve-audit-lab
Reproducible numerical checks for published research figures, with synthetic controls

## Scope

An exploratory screen for shared shapes in research figures, not a test for fabrication. Work in a separate, private data directory. Use trusted or sandboxed inputs. Review the proceedings host's terms before batch access. No papers, named leads or per-paper results are included here.

```sh
python3 -m venv .venv
. .venv/bin/activate
pip install -r requirements.txt
python -m unittest -v
repo=$PWD
mkdir -p ../local-data && cd ../local-data
curl -fsSL https://proceedings.mlr.press/v267/ -o index
python "$repo/collect.py" 10  # small pilot; accepts a target count
python "$repo/extract.py"
python "$repo/match.py"
```

Alternatively skip collection and put local PDFs in an empty data directory. Requires curl for collection. Use a fresh directory for every corpus; extraction caches JSON by stem. Check successful file counts before interpreting coverage. Selection uses title terms and stable priority order in collect.py, not random sampling.

- Extraction: stroked contiguous line paths, monotone x, at least 20 vertices. Raster figures, many curves encoded as Beziers and short series are missed. Multiple paths may represent one series. Vertices are not necessarily measurements.
- `pairs.tsv` (no header): file stem, zero-based path index, one-based page for each path, vertex count, signed cosine of second differences, slope and max absolute error in PDF points for the affine y fit (first to second). Grouped by vertex count; absolute cosine above 0.995. This does not align the x axes. Smooth curves, shared controls, redraws and clipping can generate large numbers of false matches. Pair enumeration is quadratic per length.
- `noise.tsv`: stem, path index, page, absolute cosine, seed, generator, distribution, offset. Compares the first 40 vertices to a small fixed NumPy reference bank (20 seeds, 2 generators, 2 distributions, offsets 0–500). Threshold 0.90. No multiple-testing calibration. Never interpret a hit without an independent full-series fit and controls.
- For follow-up, independently recover axis ticks and units, check captions and methods, compare against original data and ask authors about plausible explanations. No score infers intent.

## Pilot (ICML 2025)

On a 500-PDF title-filtered sample, 24,745 paths from 229 papers passed extraction; 22,282 survived the roughness filter, spanning 222 papers. 16,042 paths were long enough for the noise screen. No reference-bank hits. This is not evidence that the figures are correct, nor a prevalence estimate. Synthetic tests cover only basic invariants, not benchmark accuracy.
