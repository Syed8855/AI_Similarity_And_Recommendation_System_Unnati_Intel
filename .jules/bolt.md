## 2026-05-23 - [Optimize OpenCV preprocessing]
**Learning:** Resizing an image (`cv2.resize`) before applying color space transformations (`cv2.cvtColor`) reduces the total number of pixels processed by the color converter, which leads to a direct performance boost without changing the final output significantly.
**Action:** When performing a combination of spatial and color transformation using OpenCV, always apply spatial reduction (resizing) first to limit the amount of pixel data subject to computationally heavier transformations.
