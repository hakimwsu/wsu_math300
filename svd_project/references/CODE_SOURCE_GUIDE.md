# Which sources support which parts of the code?

Checked December 11, 2026 against the 239-line analysis script, 66-line report figure builder, and 103-line poster figure builder. Code links below open the relevant lines. The [existing detailed source map](CODE_AND_SOURCE_MAP.txt) connects all 16 report bibliography entries to the analysis; this guide adds clickable navigation, the two figure builders, and supporting runtime APIs.

## What is covered?

The references cover the mathematical ideas and library operations used in these three scripts. Research papers explain update identities and approximation properties; class notes explain the underlying concepts; official documentation explains API behavior. Dataset selection, parameters, validation thresholds, and presentation choices belong to this experiment. Source references do not replace numerical validation, establish who wrote a particular implementation, or cover every possible future programming task.

## Main analysis: `work/practice.py`

| Code | What happens | Supporting sources and their scope |
| --- | --- | --- |
| [1–23](../work/practice.py#L1-L23) | Imports, optional video argument, project-relative paths, and prepared-array fallback. | [Python sys.argv][argv], [pathlib][pathlib], and [NumPy load][load] explain argument access, paths, and loading with `allow_pickle=False`. The default file and command-line convention are project choices. |
| [10–23](../work/practice.py#L10-L23) | Decode frames, keep alternate indices, convert to grayscale, resize, flatten, and assemble columns. | [ImageIO imiter][imiter], [FFmpeg][ffmpeg], [Pillow convert/resize][pillow], [ravel][ravel], and [column_stack][stack] support the operations. [C1](#class-sources) supports shapes and reshaping. Width 54, height 96, the sampling rule, and the 100-frame cap are experiment/assignment settings. |
| [24](../work/practice.py#L24) | Compute the reduced batch SVD. | [NumPy SVD][svd] and [C4](#class-sources) explain factor dimensions, descending singular values, the vector `s`, and the already-transposed `vt`. Reduced factorization alone does not truncate to rank q. |
| [28–59](../work/practice.py#L28-L59) | Demonstrate one update using the first two ten-frame blocks. | [R1 and R2](#research-and-mathematical-sources) support projection, residual QR, a smaller core SVD, and updating both factors; [C3/C4](#class-sources), [QR][qr], and [block][block] support the underlying operations. This teaching demonstration does not include the second QR used in the reusable routine. `U20` here refers to twenty input frames, not retained rank 20. |
| [61–78](../work/practice.py#L61-L78) | Define the reusable function, convert to float, check inputs, initialize, and retain up to q components. | [asarray][asarray], [NumPy SVD][svd], and [R1](#research-and-mathematical-sources) support the conversion/factorization/update framework. Input guards and optional `q=None` behavior are implementation choices. |
| [80–90](../work/practice.py#L80-L90) | Form `M=U.T@B`, subtract the explained part, factor the residual, and assemble K. | [R1, Section 2.2, equations 16–19](https://arxiv.org/html/2302.09149v1), [R2](https://www.merl.com/publications/TR2006-059), [C3](#class-sources), [QR][qr], and [block][block] support the block-update construction. |
| [92–100](../work/practice.py#L92-L100) | Reorthogonalize the expanded basis, factor `basis_R @ K`, truncate, and update temporal weights. | [R3](#research-and-mathematical-sources) motivates attention to orthogonality; [C3/C4](#class-sources) and [QR][qr] and [SVD][svd] documentation support the factorizations. If `[U,Q]=basis@basis_R`, replacing K with `basis_R@K` preserves the represented matrix. This algebraic correction is visible in the implementation; the project does not claim to implement Zhang's complete modified algorithm. |
| [78](../work/practice.py#L78) and [96](../work/practice.py#L96) | Apply rank truncation at initialization and every update. | [R1](#research-and-mathematical-sources) and [C5](#class-sources) support retained-component truncation. Repeated truncation can discard information; it need not produce the same approximation as a final batch truncation. |
| [106–144](../work/practice.py#L106-L144) | Check the known 4-by-5 matrix and full-video reconstruction, spectrum, and orthogonality. | [C2](#class-sources), [norm][norm], [allclose][allclose], and [assert_allclose][assert] support tolerances and diagnostics. The known singular values `5,5,2,0` follow from this test matrix. The `1e-12` and `1e-10` thresholds are specified project checks, not universal guarantees from the papers. |
| [161–180](../work/practice.py#L161-L180) | Run each retained rank independently, reconstruct, calculate relative errors, and compare against the batch tail error. | [R4, pages 2–3](#research-and-mathematical-sources), [C5](#class-sources), [broadcasting][broadcast], and [norm][norm] support reconstruction and the optimal batch baseline. The batch tail-error theorem does not make the incrementally truncated result globally optimal. |
| [181–188](../work/practice.py#L181-L188) | Count stored factor bytes and reshape selected reconstructed frames. | [ndarray.nbytes][nbytes], [dtype.itemsize][itemsize], [C1/C5](#class-sources), and the arrays' shapes support the arithmetic. Counts compare float64 factors, a dense float64 matrix, and prepared uint8 pixels; they do not measure peak memory or encoded-video compression. |
| [191–197](../work/practice.py#L191-L197) | Export the comparison table as CSV. | [NumPy savetxt][savetxt] explains delimiters, headers, and numeric formats. Column names and reported measurements are project outputs. |
| [150–159](../work/practice.py#L150-L159), [199–239](../work/practice.py#L199-L239) | Plot spectra, errors, and image reconstructions; export figures; optionally show windows. | [Matplotlib semilogy][semilogy], [plot][plot], [subplots][subplots], [imshow][imshow], and [savefig][savefig] support these calls. Rank choices, labels, frame 47, shared display limits, and arrangement are project-specific. Errors are calculated before display clipping. |

The singular-value vector is broadcast across U's columns in `(U*s)@vt`. For frame j, component i has coefficient `s[i]*vt[i,j]`. This joins [C4](#class-sources), [R4](#research-and-mathematical-sources), and [NumPy broadcasting][broadcast] to the actual reconstruction expression.

## Report figure builder

[`work/report_build/build_report_figures.py`](../work/report_build/build_report_figures.py) reruns the existing analysis and renders its results at report sizes. It does not introduce another SVD algorithm.

| Code | Connection to sources |
| --- | --- |
| [1–18](../work/report_build/build_report_figures.py#L1-L18) | [pathlib][pathlib] locates the project, [sys.argv][argv] supplies `--no-show`, [runpy.run_path][runpy] executes `practice.py` and returns its globals, [threadpoolctl][threads] limits supported native thread pools, and the [Agg backend][backends] permits file rendering. Scientific references are inherited through the analysis script. |
| [19–26](../work/report_build/build_report_figures.py#L19-L26) | [Matplotlib rcParams][rcparams] controls typography. The selected sizes are presentation decisions. |
| [28–35](../work/report_build/build_report_figures.py#L28-L35) | [semilogy][semilogy], [subplots][subplots], and [savefig][savefig] display/export the batch and untruncated spectra. |
| [37–46](../work/report_build/build_report_figures.py#L37-L46) | [plot][plot] displays the already computed rank errors; [R4](#research-and-mathematical-sources) explains the batch baseline. |
| [48–66](../work/report_build/build_report_figures.py#L48-L66) | [imshow][imshow], [subplots][subplots], and [subplots_adjust][adjust] explain the frame panels and spacing; [savefig][savefig] exports them. Image selection, labels, tick locations, and layout are project choices. |

## Poster figure builder

[`work/report_build/build_poster_figures.py`](../work/report_build/build_poster_figures.py) reuses the same prepared data, ranks, factors, and measured errors. Its four output figures are presentation assets for this experiment.

| Code | Connection to sources |
| --- | --- |
| [1–25](../work/report_build/build_poster_figures.py#L1-L25) | [pathlib][pathlib], [sys.argv][argv], [runpy][runpy], [threadpoolctl][threads], and [Agg][backends] support paths, directory creation, analysis reuse, and rendering. |
| [27–40](../work/report_build/build_poster_figures.py#L27-L40) | [rcParams][rcparams] supports font/style settings. The colors and sizes are project-specific. |
| [42–51](../work/report_build/build_poster_figures.py#L42-L51) | [imshow][imshow], [subplots][subplots], [subplots_adjust][adjust], and [savefig][savefig] support the timeline. Indices 0,26,46,85 were selected for this recording. |
| [53–74](../work/report_build/build_poster_figures.py#L53-L74) | [imshow][imshow] and [subplots][subplots] display batch/incremental reconstructions from `practice.py`; [C5](#class-sources) and [R4](#research-and-mathematical-sources) provide reconstruction context. The two-row comparison layout is a project design choice. |
| [76–89](../work/report_build/build_poster_figures.py#L76-L89) | [plot][plot] draws stored relative errors and [PercentFormatter][percent] formats values as percentages. `xmax=1` makes 0.04 display as 4%; it does not change the stored errors. |
| [91–103](../work/report_build/build_poster_figures.py#L91-L103) | [semilogy][semilogy] and [savefig][savefig] display/export the stored spectra. Tick choices, colors, and legend settings are project-specific. |

## Research and mathematical sources

- **R1 — Kühl, Fischer, Hinze and Rung (2023):** [paper, version 1](https://arxiv.org/abs/2302.09149v1). Section 2.2, equations 16–19, supports the block incremental update and small-core construction.
- **R2 — Brand (2006):** [Fast Low-Rank Modifications of the Thin Singular Value Decomposition](https://www.merl.com/publications/TR2006-059). Supports thin-SVD update identities and related sequential factorization ideas.
- **R3 — Zhang (2022):** [An answer to an open question in the incremental SVD, version 2](https://arxiv.org/abs/2204.05398v2). Sections 3–4 discuss orthogonality issues and modifications. This is stability background rather than a claim to implement that complete algorithm.
- **R4 — Anil Damle, Cornell CS 3220:** [SVD notes](https://www.cs.cornell.edu/courses/cs3220/2020fa/SVD.pdf). Page 2 explains weighted rank-one components; page 3 gives the optimal batch approximation and discarded-singular-value error.

## Class sources

- **C1 — September 18, arrays and reshaping:** [NumPy notebook](https://github.com/say-yas/wsu_math300/blob/8acbae688a5e5ef588dca37c5ca6f17b00600ac4/Sep18/class_intro_numpy_2.ipynb), cells 3 and 10.
- **C2 — September 25, floating point and tolerances:** [practice notebook](https://github.com/say-yas/wsu_math300/blob/2e41141c9a3646473619b922458d42a1e5333f66/Sep25/complexity_fp_convergence_practice.ipynb), cells 12 and 14–16.
- **C3 — November 6, projection and reduced QR:** [decompositions notebook](https://github.com/say-yas/wsu_math300/blob/ef5f38f850dabb9a1f19068884ba4b0fa7bb2a5b/Nov6_decompositions/decompositions.ipynb), cells 20–25.
- **C4 — November 9, reduced SVD and Vt:** [SVD notebook](https://github.com/say-yas/wsu_math300/blob/435aab704ac2701d771769e232c75295ec97bba9/Nov9_SVD_similarity_transformations/svd-eigenspaces.ipynb), cells 6–9.
- **C5 — November 13, low-rank image reconstruction:** [image-compression notebook](https://github.com/say-yas/wsu_math300/blob/2242bf2f92da2d12b0ac8d933342b008428daaa1/Nov13_Imagecompression/svd_image_compression.ipynb), cells 3–6.

Cell numbers are zero-based. The existing source map also records the shared Overleaf material and assignment handout; the directly verified concepts above use pinned GitHub notebooks.

## Data, choices, and validation

The recording and [metadata](../data/metadata.json) establish the measured 184 decoded / 92 retained frames and the 5184-by-92 matrix. The [saved CSV](../outputs/rank_comparison.csv) records this experiment's errors and byte counts. External references do not independently establish those measurements. Numerical assertions and reproducible runs check implementation behavior; citations explain why the methods and API calls make sense.

The existing [verified-source notes](VERIFIED_SOURCES.txt) also identify MIT Strang's SVD lecture and Fareed–Singler's incremental POD analysis as optional background. Neither is represented as an additional implemented algorithm or as a direct guarantee for this experiment.

The guide covers the substantial operations in the three current Python scripts. New algorithms, borrowed code, or additional packages would need their own relevant references and checks. Ordinary loops, indexing, labels, and parameter choices do not acquire an external author simply because library documentation is cited.

## Official API links

NumPy links use the 2.4 documentation branch. Python links use 3.14, matching the documented reproduction's interpreter family. Other stable documentation describes API behavior; installed experiment versions remain pinned in [requirements.txt](../requirements.txt).

[argv]: https://docs.python.org/3.14/library/sys.html#sys.argv
[pathlib]: https://docs.python.org/3.14/library/pathlib.html
[runpy]: https://docs.python.org/3.14/library/runpy.html#runpy.run_path
[threads]: https://pypi.org/project/threadpoolctl/
[load]: https://numpy.org/doc/2.4/reference/generated/numpy.load.html
[asarray]: https://numpy.org/doc/2.4/reference/generated/numpy.asarray.html
[ravel]: https://numpy.org/doc/2.4/reference/generated/numpy.ravel.html
[stack]: https://numpy.org/doc/2.4/reference/generated/numpy.column_stack.html
[svd]: https://numpy.org/doc/2.4/reference/generated/numpy.linalg.svd.html
[qr]: https://numpy.org/doc/2.4/reference/generated/numpy.linalg.qr.html
[block]: https://numpy.org/doc/2.4/reference/generated/numpy.block.html
[broadcast]: https://numpy.org/doc/2.4/user/basics.broadcasting.html
[norm]: https://numpy.org/doc/2.4/reference/generated/numpy.linalg.norm.html
[allclose]: https://numpy.org/doc/2.4/reference/generated/numpy.allclose.html
[assert]: https://numpy.org/doc/2.4/reference/generated/numpy.testing.assert_allclose.html
[nbytes]: https://numpy.org/doc/2.4/reference/generated/numpy.ndarray.nbytes.html
[itemsize]: https://numpy.org/doc/2.4/reference/generated/numpy.dtype.itemsize.html
[savetxt]: https://numpy.org/doc/2.4/reference/generated/numpy.savetxt.html
[imiter]: https://imageio.readthedocs.io/en/stable/_autosummary/imageio.v3.imiter.html
[ffmpeg]: https://imageio.readthedocs.io/en/stable/_autosummary/imageio.plugins.ffmpeg.html
[pillow]: https://pillow.readthedocs.io/en/stable/reference/Image.html
[semilogy]: https://matplotlib.org/stable/api/_as_gen/matplotlib.pyplot.semilogy.html
[plot]: https://matplotlib.org/stable/api/_as_gen/matplotlib.axes.Axes.plot.html
[subplots]: https://matplotlib.org/stable/api/_as_gen/matplotlib.pyplot.subplots.html
[imshow]: https://matplotlib.org/stable/api/_as_gen/matplotlib.pyplot.imshow.html
[savefig]: https://matplotlib.org/stable/api/_as_gen/matplotlib.figure.Figure.savefig.html
[adjust]: https://matplotlib.org/stable/api/_as_gen/matplotlib.figure.Figure.subplots_adjust.html
[percent]: https://matplotlib.org/stable/api/ticker_api.html#matplotlib.ticker.PercentFormatter
[rcparams]: https://matplotlib.org/stable/users/explain/customizing.html
[backends]: https://matplotlib.org/stable/users/explain/figure/backends.html
