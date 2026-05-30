## $(date +%Y-%m-%d) - [OpenCV Image Preprocessing Optimization]
**Learning:** For optimal OpenCV image preprocessing performance, resizing images (`cv2.resize`) to their target dimensions before applying color space transformations (`cv2.cvtColor`) significantly reduces the number of processed pixels, improving preprocessing speed by nearly 3x.
**Action:** Always apply `cv2.resize` before `cv2.cvtColor` when downscaling images in OpenCV pipelines.

## $(date +%Y-%m-%d) - [Rejection Sampling vs List Comprehension Optimization]
**Learning:** For performance-critical loops requiring random selection from a list while excluding a specific item, rejection sampling (looping until a valid item is picked) is significantly more efficient (measured ~60x faster for lists of ~200 items) than list comprehensions coupled with `np.random.choice`.
**Action:** When picking a random item excluding a specific one, prefer using a `while True` loop with a direct choice and condition, rather than generating an entirely new list using a list comprehension.
