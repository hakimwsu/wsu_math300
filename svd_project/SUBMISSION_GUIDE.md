# Final submission guide

Prepared December 11, 2026.

## Files and link to turn in

- **Crowdmark:** upload [final-poster.pdf](poster/final-poster.pdf). It is one landscape page, 48 inches wide by 36 inches high.
- **Canvas:** use the existing repository link: [hakimwsu/wsu_math300](https://github.com/hakimwsu/wsu_math300). The project is in [svd_project](https://github.com/hakimwsu/wsu_math300/tree/main/svd_project).

The final-project brief gives Friday, December 11, 2026 for these submissions. Check the exact cutoff and submission receipt in the course systems.

## Supporting files

The report has already been submitted. The [report copy in this repository](report/svd_project.pdf) remains supporting material for the mathematics and references. The remaining final deliverables are the poster PDF and the repository link listed above.

The [README](README.md) gives installation and run instructions. The [code and source guide](references/CODE_SOURCE_GUIDE.md) explains what each reference supports. The [final checklist](FINAL_PROJECT_CHECKLIST.txt) records the verification results.

## Reproduce the results

From the repository root in PowerShell:

```powershell
cd svd_project
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe work/practice.py --no-show
```

The included prepared frames reproduce the experiment without the original video. The command saves plots and `outputs/rank_comparison.csv`. Omit `--no-show` when you want the plot windows.

## Final handoff

- Open the poster's uploaded preview and confirm that it is one complete page.
- Confirm that the Canvas link opens the repository and its `svd_project` folder.
- Save the Crowdmark and Canvas submission receipts.
- Check your individual oral appointment. The poster must be submitted before the oral.
- Bring a cloned repository and a working local environment to the oral.

Requirements: [official incremental SVD project brief](https://github.com/say-yas/wsu_math300/blob/main/project_proposals/incremental_svd_project.tex).
