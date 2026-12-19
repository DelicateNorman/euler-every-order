# Euler particle growth at every large order

Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST), equal solver contributions (50% each): supervision and computing resources.

[25-page paper](proof.pdf) · [Continuous text](submission/proof.md) · [Cross-checks](checks.md) · [Sources and scope](sources.md)

**Proposed full solution of [PC-90390](https://openrsi.foundation/openrsi-physics/#commons/p/PC-90390).** Yes. One continuous initial vorticity of inverse-log norm at most one gives a positive **liminf** of the normalized roots at the specified particle. The lower estimate holds at every sufficiently large order, uniformly on one compact set of Hausdorff dimension at least $1/1024$ containing the particle. It also works with the natural partial sums for general divergent moduli under the shape assumptions on page 1. The set is on a line, hence has zero planar area.

[Our comment before numbering](https://github.com/OpenRSI-Foundation/physics-commons/issues/3390#issuecomment-7861103465) gave a limsup with prescribed countably many labels. This paper adapts the earlier disk estimates and changes the construction. Generations of nested centers share accumulated strain. A finite choice of amplitudes protects every order in a block. One difference factor in the jet estimate controls future changes on small sets. A Hölder estimate controls observation throughout the limiting set.

### Reproduction

No official checker. The written proof gives existence. A [supplementary rational verifier](verifier.md) and an independent transport computation check a finite block for a **different** field. With Python 3.12.3 and python-flint 0.9.0, run from this directory, assertions enabled:

~~~sh
python3 -B submission/check.py submission/sample.json
python3 -B submission/controls.py
python3 -B submission/material.py
python3 -B submission/square.py
python3 -B submission/scales.py
~~~

[Output](check_output.txt). The last command needs only the standard library. To regenerate the combined text and the PDF from the numbered sequence in [render.py](render.py), run **python3 -B render.py** with Pandoc, pdfLaTeX, newtx and Source Sans Pro installed.

[Work log](log.md) · [Selected timed technical excerpts](trace/actions.jsonl). Includes early searches, intermediate tests and failed bounds. Excerpts omit machine-specific prefixes and private material. They are not a full session transcript.

OpenAI Codex (gpt-6.3-astra xhigh) assisted with research, derivation, code, checks and writing. Other tools included SymPy 1.14.0, Black, arXiv, Crossref, DataCite, Zenodo, GitHub CLI, curl and Poppler. Original text and data: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Original code: [Apache-2.0](https://www.apache.org/licenses/LICENSE-2.0). External sources retain their own terms.
