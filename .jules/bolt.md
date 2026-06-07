## 2026-06-07 - [Optimize create_triplet_generator with rejection sampling]
**Learning:** For single-element random selection with exclusion conditions in tight data-generator loops, rejection sampling with standard `random.choice` is massively faster (~37x) than using `np.random.choice` with dynamically created list comprehensions.
**Action:** When picking a random item from a list while excluding a specific item, use a `while True` loop with `random.choice` instead of `[x for x in list if x != target]` combined with `np.random.choice`.
