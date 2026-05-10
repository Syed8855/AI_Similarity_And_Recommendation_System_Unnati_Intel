## 2026-05-10 - Optimize OpenCV Image Preprocessing
**Learning:** For optimal OpenCV image preprocessing performance, resizing images (`cv2.resize`) to their target dimensions before applying color space transformations (`cv2.cvtColor`) significantly reduces the number of processed pixels, improving speed.
**Action:** Always resize images to their target dimensions before applying color space transformations or other pixel-level operations to minimize computational load.
