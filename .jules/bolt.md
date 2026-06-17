
## 2026-06-17 - [Optimize triplet generator random selections]
**Learning:** For single-element random selection in tight Python loops, `np.random.choice` paired with list comprehensions introduces significant overhead compared to the standard library's `random.choice`.
**Action:** When performance is critical and avoiding a specific item from a list is needed, use `random.choice` combined with rejection sampling (a `while` loop until a valid choice is found). This was shown to yield an ~55x speedup for a list of length ~200.
