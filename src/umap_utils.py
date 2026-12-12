def embedding_columns(table):
    return [c for c in table.columns if c.lower() in {"umap1", "umap_1", "x", "umap2", "umap_2", "y"}]
