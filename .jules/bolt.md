## 2026-05-19 - [OpenCV Image Preprocessing Optimization]
**Learning:** For optimal OpenCV image preprocessing performance, resizing images (`cv2.resize`) to their target dimensions *before* applying color space transformations (`cv2.cvtColor`) significantly reduces the number of processed pixels and overhead.
**Action:** Always verify the sequence of OpenCV preprocessing steps and prioritize resizing large source images early in the pipeline before performing per-pixel transformations.
