# Presentation Demo Flow

This folder contains a short presentation-focused notebook for the four demo points:

1. QC confirms source data and perturbation-readiness tables exist.
2. Shared oNMF programs provide the common D-SPIN state space.
3. Context-specific `J` matrices summarize inferred regulatory landscapes.
4. OneK1K projection ranks predicted aging-signature-opposing candidates.

It also contains `modular_repository_presentation.ipynb`, a separate presentation notebook organized around the modular Python repository:

1. Data ingestion and dataset contract: `src/data_qc.py`
2. Shared gene programs: `src/onmf_programs.py`
3. Context-specific program D-SPIN: `src/dspin_program.py`
4. Directed gene-level regulators: `src/dspin_gene.py`

It also contains `curated_perturbation_walkthrough.ipynb`, a separate end-to-end presentation notebook for the curated perturbation subset:

1. Program discovery check
2. Context rewiring heatmap using `Delta J`
3. OneK1K aging-associated projection
4. Perturbation ranking output with off-target flag checks

It also contains `validation_suite_walkthrough.ipynb`, a separate presentation notebook for the three-pronged validation suite:

1. Generative fidelity
2. Structural network accuracy
3. Aging benchmark versus pert2state_model

## Start In Jupyter

```bash
source "/opt/anaconda3/etc/profile.d/conda.sh"
conda activate cdd203-dspin-inflammaging
cd "/Users/jieunlee/Library/CloudStorage/Dropbox/UCSF AICD3 2025/VS code/AWS EC2/My Project/CDD203_DSPIN_Inflammaing"
jupyter notebook presentation_demo/demo_flow_presentation.ipynb
```

For the modular repository presentation, use:

```bash
jupyter notebook presentation_demo/modular_repository_presentation.ipynb
```

For the curated perturbation walkthrough, use:

```bash
jupyter notebook presentation_demo/curated_perturbation_walkthrough.ipynb
```

For the validation suite walkthrough, use:

```bash
jupyter notebook presentation_demo/validation_suite_walkthrough.ipynb
```

In Jupyter, select kernel `Python (cdd203-dspin-inflammaging)`, then run:

```text
Kernel > Restart Kernel and Run All Cells
```

## Run From Terminal

```bash
source "/opt/anaconda3/etc/profile.d/conda.sh"
conda activate cdd203-dspin-inflammaging
cd "/Users/jieunlee/Library/CloudStorage/Dropbox/UCSF AICD3 2025/VS code/AWS EC2/My Project/CDD203_DSPIN_Inflammaing"
jupyter nbconvert --to notebook --execute --inplace presentation_demo/demo_flow_presentation.ipynb
```
