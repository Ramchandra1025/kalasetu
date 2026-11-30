# KalaSetu IEEE Research Paper

This folder contains an IEEE conference-style LaTeX draft, a verified BibTeX bibliography, and three black-and-white vector figures. The manuscript is based on the checked-in implementation and saved research artifacts in the parent project.

## Compile

Upload the complete folder to Overleaf and select `main.tex`, or compile locally in a LaTeX environment that includes IEEEtran:

```text
pdflatex main.tex
bibtex main
pdflatex main.tex
pdflatex main.tex
```

The figures are vector PDF files in `figures/`. The source diagram generator is `figures/make_figures.py`.

## Before academic submission

- Replace the author, department, institution, location, and email placeholders in `main.tex`.
- Have the listed authors verify every technical claim against the current code and data and take responsibility for the submitted text.
- Keep the AI-use statement in the acknowledgments and check the target venue's current author instructions.
- Review the target conference's page limit, topic fit, reference requirements, and any additional submission policies.
- The saved model and module metrics are marked as diagnostics because the local fixtures are synthetic or controlled. Do not present them as real-world performance.
- This repository snapshot has no valid held-out pricing result, no timestamped sales dataset, no verified marketplace-impact study, and no independently sourced craft-product evaluation set.

## Folder map

- `main.tex`: IEEEtran conference manuscript entry point
- `references.bib`: references used by the manuscript
- `sections/`: separate content sections
- `figures/`: generated vector figures and their source generator
