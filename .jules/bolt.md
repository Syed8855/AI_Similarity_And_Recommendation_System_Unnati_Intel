## 2026-05-25 - [Optimize Random Selection in Data Generators]
 **Learning:** [For performance-critical loops requiring random selection from a list while excluding a specific item, rejection sampling (looping until a valid item is picked) is significantly more efficient than list comprehensions or set-based filtering.]
 **Action:** [Use rejection sampling for exclusion-based random selection in data generators to improve training performance next time.]
