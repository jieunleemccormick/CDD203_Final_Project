from sklearn.model_selection import train_test_split


def split_cells(cell_ids, test_size=0.5, random_state=0):
    return train_test_split(list(cell_ids), test_size=test_size, random_state=random_state)


def split_perturbations(perturbations, test_size=0.5, random_state=0):
    return train_test_split(list(perturbations), test_size=test_size, random_state=random_state)
