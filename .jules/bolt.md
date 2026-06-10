## 2026-06-10 - [Optimize OpenCV preprocessing]
**Learning:** For optimal OpenCV image preprocessing performance, resizing images (`cv2.resize`) to their target dimensions before applying color space transformations (`cv2.cvtColor`) significantly reduces the number of processed pixels and is faster.
**Action:** Always resize images before performing color space conversion in preprocessing pipelines.
