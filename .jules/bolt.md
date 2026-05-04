## 2025-10-31 - [OpenCV Image Preprocessing Optimization]
**Learning:** For optimal OpenCV image preprocessing performance, resize images (`cv2.resize`) to their target dimensions before applying color space transformations (`cv2.cvtColor`) to reduce the number of processed pixels.
**Action:** Always check the order of resize and cvtColor operations in image processing pipelines and swap them if possible.

## 2025-10-31 - [Sampling Optimization]
**Learning:** For performance-critical loops requiring random selection from a list while excluding a specific item, rejection sampling (looping until a valid item is picked) is significantly more efficient than list comprehensions or set-based filtering.
**Action:** Replace list comprehensions filtering single items with rejection sampling in high-frequency loops like data generators.
