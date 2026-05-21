## 2026-05-21 - OpenCV Image Preprocessing Optimization
**Learning:** For optimal OpenCV image preprocessing performance, resize images (`cv2.resize`) to their target dimensions before applying color space transformations (`cv2.cvtColor`) to reduce the number of processed pixels.
**Action:** Always resize images before color space transformations when applicable, as it yields a significant performance improvement.
