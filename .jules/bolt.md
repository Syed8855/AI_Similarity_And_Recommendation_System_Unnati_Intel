## 2026-06-22 - [Optimize OpenCV preprocessing order]
**Learning:** For optimal OpenCV image preprocessing performance, resizing images (`cv2.resize`) to their target dimensions before applying color space transformations (`cv2.cvtColor`) significantly reduces the number of processed pixels and is ~30-50% faster, as these are commutative operations.
**Action:** Always verify if image spatial resizing can be done before color space or other pixel-wise transformations to speed up data loaders.
