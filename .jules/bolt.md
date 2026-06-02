## 2026-06-02 - [Tight Loop Rejection Sampling]
**Learning:** In highly repetitive loops, `np.random.choice` coupled with list comprehensions for excluding single elements presents massive overhead due to array allocations and NumPy C-API call costs.
**Action:** Always prefer the standard library `random.choice` with rejection sampling (`while True` until a valid choice is made) for simple exclusions in tight loops. This was observed to be ~50x faster.
