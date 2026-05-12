## 2026-05-12 - OpenCV image processing order optimization
**Learning:** For optimal OpenCV image preprocessing performance, resizing images (`cv2.resize`) to their target dimensions before applying color space transformations (`cv2.cvtColor`) significantly reduces the number of processed pixels, improving overall speed.
**Action:** Always resize images to their target dimensions before applying color space conversions when preprocessing images with OpenCV.
