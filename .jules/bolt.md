## 2025-03-01 - OpenCV Image Preprocessing Bottleneck
**Learning:** Applying color space transformations (`cv2.cvtColor`) before resizing (`cv2.resize`) processes millions of unnecessary pixels on original high-res images.
**Action:** Always resize images to their target dimensions *before* applying color space transformations to drastically reduce the number of pixels processed.
