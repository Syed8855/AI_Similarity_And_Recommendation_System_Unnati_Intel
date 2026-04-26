## 2024-04-26 - Project Overview
## 2024-04-26 - OpenCV Preprocessing Optimization
**Learning:** In image preprocessing pipelines using OpenCV, color space transformations (like `cv2.cvtColor`) scale linearly with the number of pixels. Performing these operations on full-resolution images is a common, hidden bottleneck.
**Action:** For optimal performance, always resize images (`cv2.resize`) to their target dimensions *before* applying color space transformations or other pixel-wise operations to drastically reduce the number of processed pixels.
