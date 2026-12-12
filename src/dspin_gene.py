import pandas as pd


def regulator_edge_table(edges, min_abs_weight=0.0):
    table = pd.DataFrame(edges)
    weight_col = "weight" if "weight" in table.columns else table.columns[-1]
    return table.loc[table[weight_col].abs() >= min_abs_weight].copy()


def directed_pseudolikelihood_edges(coefficients, source_names=None, target_names=None, min_abs_weight=0.0):
    table = pd.DataFrame(coefficients)
    if source_names is None:
        source_names = list(table.index)
    if target_names is None:
        target_names = list(table.columns)
    table.index = source_names
    table.columns = target_names
    rows = []
    for source in table.index:
        for target in table.columns:
            if source == target:
                continue
            weight = float(table.loc[source, target])
            if abs(weight) >= min_abs_weight:
                rows.append({"source": source, "target": target, "weight": weight})
    return pd.DataFrame(rows).sort_values("weight", key=lambda s: s.abs(), ascending=False)


def gene_to_program_regulators(gene_effects, program_loadings, gene_col="gene"):
    effects = pd.DataFrame(gene_effects)
    loadings = pd.DataFrame(program_loadings)
    merged = effects.merge(loadings, on=gene_col, how="inner")
    effect_cols = [c for c in effects.columns if c != gene_col]
    program_cols = [c for c in loadings.columns if c != gene_col]
    rows = []
    for effect_col in effect_cols:
        for program_col in program_cols:
            weight = (merged[effect_col] * merged[program_col]).sum()
            rows.append({"regulator": effect_col, "program": program_col, "weight": float(weight)})
    return pd.DataFrame(rows).sort_values("weight", key=lambda s: s.abs(), ascending=False)


def apply_crispri_knockdown_prior(edge_table, knockdown_table, regulator_col="source"):
    edges = pd.DataFrame(edge_table).copy()
    priors = pd.DataFrame(knockdown_table).copy()
    if regulator_col not in edges.columns:
        regulator_col = "regulator"
    return edges.merge(priors, left_on=regulator_col, right_on="gene", how="left")
