## 2026-05-07 - [Optimize image resizing and array sampling in Triplet Generator]
**Learning:** Rejection sampling is ~85-90% faster for random selection from arrays in tight loops compared to list comprehensions. Additionally, resizing images before color space conversion reduces the number of pixels processed.
**Action:** Apply rejection sampling when picking single elements from lists, and resize images before applying pixel-level operations in OpenCV.
