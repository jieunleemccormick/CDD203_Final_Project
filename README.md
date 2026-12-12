# CDD203 A context-aware map of inflammaging regulation

Portfolio-quality D-SPIN project scaffold for modeling context-specific immune regulatory networks and predicted inflammatory aging-signature modulation in primary human CD4+ T cells.

## Author

Jieun Lee


## Research Gap

Single-cell perturbation studies often report perturbation-level differential expression, but they do not always model how gene programs interact as a context-specific regulatory landscape. This project uses D-SPIN to connect CRISPRi perturbation responses, shared oNMF gene programs, stimulation-context rewiring, and an external CD4+ T-cell aging signature.

## Project Overview

Processed CZI Zhu Perturb-seq resources feed into QC, shared oNMF, ternary program-state discretization, context-specific D-SPIN fitting, regulator inference, aging-signature projection, in-silico clamping, candidate ranking, and final figures/reports.

<img width="2688" height="1512" alt="AD203 Final Project Overview" src="https://github.com/user-attachments/assets/afeb641e-2a5c-4b85-9cdc-fbfc755172d6" />



## Method and Usage

### 1. Technical Description of the Method and Implementation

This project implements a reproducible D-SPIN-based workflow (Jiang et al., Cell 2026, Ref.2) for modeling context-specific immune regulatory landscapes and predicting how CRISPRi perturbations may oppose a CD4+ T-cell aging-associated expression signature. The main scientific dataset is the primary human CD4+ T-cell genome-scale CRISPRi Perturb-seq dataset (Zhu et al., Cell 2026, Ref.1), with four donors and three CD3/CD28/CD2 re-stimulation contexts: `Rest`, `Stim8hr`, and `Stim48hr`. These contexts are treated as stimulation states, not age labels. Aging-associated interpretation is introduced separately by projecting an external OneK1K-derived CD4+ T-cell aging differential-expression signature into the learned program space.

The repository is organized as a lightweight, modular analysis package. The full analysis is represented by notebooks in `notebooks/`, presentation-oriented notebooks in `presentation_demo/`, reusable implementation code in `src/`, configuration in `configs/pipeline_config.yaml`, and tests in `tests/`. 


Data loading and configuration are handled by `src/data.py` and `src/data_qc.py`. `load_config()` reads `configs/pipeline_config.yaml`, which defines the source project, stimulation contexts, donors, number of programs, ternary state values, and expected source-result locations. `source_path()` resolves configured source-result directories, and `require_existing()` enforces that required inputs are present. QC helpers load CSV or JSON tables, summarize donor-context coverage, filter perturbation guides by minimum cell coverage and optional off-target flags, and load the external OneK1K aging-associated signature table with an expected gene column.

Shared gene-program discovery is implemented in `src/onmf_programs.py`. Genes can first be filtered by negative-binomial-style variability using `nb_cv_filter()`, which ranks genes by squared coefficient of variation. `fit_onmf()` fits a non-negative matrix factorization model using scikit-learn `NMF`, returning per-cell program usage scores, program loadings, and the fitted model. `consensus_onmf()` repeats oNMF across multiple random seeds and averages the resulting program components to provide a simple consensus representation. Continuous program scores are converted into a common ternary D-SPIN state space using `discretize_program_scores()`, which fits a three-cluster K-means model separately for each program and maps ordered cluster centers to `-1`, `0`, and `1`.

The program-level D-SPIN model is implemented in `src/dspin_program.py`. The core state model represents each cell or perturbation response as a vector of ternary program states $s_i \in \{-1, 0, 1\}$. The program-state energy is computed as an interaction term plus an optional perturbation or field term:

$$E(\mathbf{s}) = \sum_{i,j} J_{ij} s_i s_j + \sum_i h_i s_i$$

Here, $\mathbf{J}$ is the inferred context-specific program interaction matrix and $\mathbf{h}$ is a program-level response vector. `program_energy()` evaluates this score. `fit_context_dspin()` provides the project scaffold's lightweight context-specific fitting implementation: it centers the observed ternary states, estimates a covariance-like program interaction matrix, applies an L1-style soft threshold to reduce weak edges, removes the diagonal, and returns both the inferred `J` matrix and the control-state mean vector as `h_control`. The undirected `J` matrix is interpreted as coordinated or opposing program-state structure within a stimulation context, not as a causal graph.

Context rewiring is represented by comparing inferred `J` matrices across stimulation contexts. `delta_j()` computes the difference between two context matrices, and `ranked_rewiring_edges()` extracts all upper-triangle program-pair changes, ranks them by absolute `Delta J`, and returns a table of the strongest inferred context-specific rewiring events. `clamp_states()` supports in-silico state clamping by fixing selected program dimensions to specified ternary values. `edge_sensitivity()` perturbs a selected edge in `J` to support sensitivity-style notebook demonstrations.

Gene-level directional regulator hypotheses are handled separately in `src/dspin_gene.py`. This distinction is important: program-level `J` is undirected and should not be treated as causal. Directional regulator candidates are generated using asymmetric gene-level coefficient tables. `directed_pseudolikelihood_edges()` converts a coefficient matrix into ranked source-target edges after removing self-edges and applying an optional absolute-weight threshold. `gene_to_program_regulators()` combines gene-level perturbation effects with program loadings to estimate regulator-program weights. `apply_crispri_knockdown_prior()` merges regulator edges with knockdown or guide-prior metadata so candidate interpretation can account for CRISPRi support and possible technical flags.

Aging-associated projection is implemented in `src/aging_projection.py` and `src/signatures.py`. `project_onek1k_to_programs()` maps an external aging-associated gene signature into the oNMF program space by merging genes shared between the signature and program loading table, multiplying each program loading by the gene-level aging score, and summing across genes. `score_perturbation_vs_aging()` compares each perturbation response vector with the projected aging-associated program vector using cosine similarity from `src/evaluation.py`; the score is negated so larger values indicate stronger predicted opposition to the aging-associated direction. `rank_perturbations()` and `src/ranking.py` sort these scores into candidate rankings. The project intentionally uses language such as predicted aging-signature opposition rather than rejuvenation or therapy.

Baselines, simulation helpers, and evaluation utilities provide lightweight validation support. `src/baselines.py` computes control means and z-score perturbation effects. `src/simulation.py` applies response vectors to a control state mean using a bounded `tanh` transform and ranks predicted state shifts by Euclidean distance. `src/evaluation.py` provides cosine similarity and moment-matching error metrics for comparing observed and predicted state distributions. Presentation and validation notebooks use these modules to show generative fidelity, structural network comparison, and aging-associated ranking against a simple pert2state-style baseline.


Core program-state model:

$$P(\mathbf{s} \mid \mathbf{J}, \mathbf{h}^{(n)}) \propto \exp\left(\sum_{i,j} J_{ij} s_i s_j + \sum_i h_i^{(n)} s_i\right)$$


where $s_i \in \{-1, 0, 1\}$ is a ternary program state, $\mathbf{J}$ is the inferred context-specific program interaction landscape, and $\mathbf{h}^{(n)}$ is the perturbation response vector.


Main scientific dataset:

- Zhu et al. 2026 genome-scale primary human CD4+ T-cell CRISPRi Perturb-seq.
- Four healthy donors.
- Genome-scale CRISPRi targeting 12,779 genes with two guides per target plus NTCs.
- Contexts: `Rest`, `Stim8hr`, `Stim48hr`.

Aging phenotype:

- External OneK1K-derived CD4+ T-cell age-associated DE signature.
- Zhu stimulation contexts are not age labels.

<img width="1896" height="1067" alt="AD203 Technical architecture overview" src="https://github.com/user-attachments/assets/4e8debf4-edcc-437a-b2fd-dc4aebb9c8fd" />


### 2. Instructions for Others to Run the Code or Use the Tool

Start from the project directory:

```

Create and activate the Conda environment:

```bash
conda env create -f environment.yml
conda activate cdd203-dspin-inflammaging
```

If the environment already exists, activate it directly:

```bash
conda activate cdd203-dspin-inflammaging
```

Install dependencies with `pip` instead if Conda is not being used:

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Before running notebooks, confirm that `configs/pipeline_config.yaml` points to the expected source project. 

That source project should contain the processed QC tables, oNMF programs, D-SPIN states, inferred `J` matrices, aging-projection outputs, rankings, mechanisms, figures, and reports listed in the config. If someone is running this on another machine, they should update the `source_project` field in `configs/pipeline_config.yaml` to their local copy of those source results.

Run the test suite from the repository root:

```bash
pytest tests
```

Open the main notebooks with JupyterLab:

```bash
jupyter lab
```

The full workflow notebooks are in `notebooks/`. A recommended order is:

```text
01_qc_and_onmf.ipynb
02_context_rewiring_dspin.ipynb
03_regulators_and_aging_ranking.ipynb
04_dspin_program_contexts.ipynb
05_context_rewiring_clamping.ipynb
06_dspin_directed_regulators.ipynb
07_aging_signature_projection.ipynb
08_in_silico_simulation_ranking.ipynb
09_mechanistic_interpretation.ipynb
```

For a shorter presentation workflow, use notebooks in `presentation_demo/`:

```bash
jupyter notebook presentation_demo/demo_flow_presentation.ipynb
jupyter notebook presentation_demo/modular_repository_presentation.ipynb
jupyter notebook presentation_demo/curated_perturbation_walkthrough.ipynb
jupyter notebook presentation_demo/validation_suite_walkthrough.ipynb
```

Inside Jupyter, select the `Python (cdd203-dspin-inflammaging)` kernel if available, then use `Kernel > Restart Kernel and Run All Cells` to execute a notebook reproducibly.

To execute a presentation notebook from the terminal instead of the browser, run:

```bash
jupyter nbconvert --to notebook --execute --inplace presentation_demo/demo_flow_presentation.ipynb
```

To use the Python modules directly, import functions from `src/`. For example:

```python
from src.data import load_config, source_path
from src.dspin_program import fit_context_dspin, delta_j, ranked_rewiring_edges
from src.aging_projection import project_onek1k_to_programs, score_perturbation_vs_aging

config = load_config("configs/pipeline_config.yaml")
onmf_dir = source_path(config, "onmf_programs")
network_dir = source_path(config, "networks")
```



Use the outputs as follows:

- QC and guide-readiness results are used to confirm donor-context coverage and perturbation quality.
- Shared oNMF outputs define the common program space used by all contexts.
- Ternary program states are the inputs to program-level D-SPIN fitting.
- Context-specific `J` matrices summarize inferred coordinated or opposing program relationships.
- `Delta J` tables identify program pairs with the strongest inferred stimulation-context rewiring.
- OneK1K aging-associated projection scores map the external age-associated signature into the program space.
- Candidate rankings prioritize perturbations with larger predicted aging-signature opposition scores.
- Directed gene-level regulator tables should be interpreted as candidate hypotheses for follow-up validation, not confirmed causal mechanisms.

When reporting results, preserve the intended interpretation language: Zhu perturbation and expression values are observed, D-SPIN `J` relationships are inferred, response vectors and aging-opposition scores are predicted, the OneK1K signature is aging-associated, and prioritized regulators are candidates for future validation.
Create the environment:

```bash
conda env create -f environment.yml
conda activate cdd203-dspin-inflammaging
```

Run tests:

```bash
pytest tests
```



## Names

Project: `CDD203_DSPIN_Inflammaing`


## References

1. Cell 2026 Vol. 189 Issue 22 Pages 6988, R. Zhu, E. Dann, J. Yan, J. Reyes Retana, R. Goto, R. C. Guitche, et al., Genome-scale perturb-seq in primary human CD4(+) T cells maps context-specific regulators of T cell programs and human immune traits
2. Cell 2026 Vol. 189 Issue 13 Pages 4159, J. Jiang, S. Chen, T. Tsou, C. S. McGinnis, T. Khazaei, Q. Zhu, et al., D-SPIN constructs regulatory network models from scRNA-seq that reveal organizing principles of perturbation response
3. Nat Rev Endocrinol 2018 Vol. 14 Issue 10 Pages 576, C. Franceschi, P. Garagnani, P. Parini, C. Giuliani and A. Santoro, Inflammaging: a new immune-metabolic viewpoint for age-related diseases
4. Nat Aging 2025 Vol. 5 Issue 8 Pages 1441, C. Franceschi, F. Olivieri, A. Moskalev, M. Ivanchenko and A. Santoro, Toward precision interventions and metrics of inflammaging


