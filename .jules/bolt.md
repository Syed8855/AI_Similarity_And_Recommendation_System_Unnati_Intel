## 2026-05-11 - [Optimize OpenCV preprocessing]
**Learning:** For optimal OpenCV image preprocessing performance, resize images (`cv2.resize`) to their target dimensions before applying color space transformations (`cv2.cvtColor`) to reduce the number of processed pixels.
**Action:** Always check the order of OpenCV operations and resize images first if they need to be downscaled.
