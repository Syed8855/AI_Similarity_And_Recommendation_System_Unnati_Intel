
## 2024-05-24 - OpenCV Processing Optimization
**Learning:** For optimal OpenCV image preprocessing performance, resizing images (`cv2.resize`) to their target dimensions *before* applying color space transformations (`cv2.cvtColor`) reduces the number of processed pixels, improving efficiency.
**Action:** Always resize images before performing color conversions when using OpenCV in computer vision pipelines.

## 2024-05-24 - Efficient List Selection
**Learning:** For performance-critical loops requiring random selection from a list while excluding a specific item, using rejection sampling (looping with `random.choice` until a valid item is picked) is significantly more efficient than using list comprehensions (`[i for i in list if i != item]`) or set-based filtering and `np.random`.
**Action:** Use the `random` module with rejection sampling for repeated excluded-item random selections instead of array generation or filtering.
