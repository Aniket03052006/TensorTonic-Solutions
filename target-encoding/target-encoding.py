def target_encoding(categories: list, targets: list) -> list:
    """
    Returns each category replaced by its mean target.
    """
    # Write code here
    sums = {}
    counts = {}

    for cat, target in zip(categories, targets):
        sums[cat] = sums.get(cat, 0) + target
        counts[cat] = counts.get(cat, 0) + 1

    means = {}

    for cat in sums:
        means[cat] = sums[cat] / counts[cat]

    return [float(means[cat]) for cat in categories]
    pass