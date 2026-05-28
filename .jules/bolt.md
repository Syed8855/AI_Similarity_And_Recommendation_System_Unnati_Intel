## 2026-05-28 - [Optimize OpenCV preprocessing]
**Learning:** For optimal OpenCV image preprocessing performance, resizing images (`cv2.resize`) to their target dimensions before applying color space transformations (`cv2.cvtColor`) significantly reduces the number of processed pixels, leading to measurable speedups.
**Action:** Always resize images to their target dimensions before applying operations that scale linearly with the number of pixels, such as color space transformations, to improve preprocessing throughput.
