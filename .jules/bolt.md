
## 2026-05-09 - [Optimize Triplet Generator]
**Learning:** Rejection sampling is significantly faster than list comprehensions when randomly selecting elements from a list while excluding specific items, especially for performance-critical loops like image triplet generation.
**Action:** Use rejection sampling (while loop until condition met) instead of list comprehension when randomly selecting an element with exclusion from small lists.
