## 2026-06-11 - [Optimize triplet generator random sampling]
 **Learning:** [For lists of size ~200 items, using the standard library's `random.choice` coupled with a rejection sampling while-loop is nearly 98% faster than using `np.random.choice` with a list comprehension filter due to the overhead of numpy function calls on small structures.]
 **Action:** [When performing repeated random selections from small lists in a tight loop where an element must be excluded, prefer standard python `random.choice` with rejection sampling over list comprehensions with `np.random.choice`.]
