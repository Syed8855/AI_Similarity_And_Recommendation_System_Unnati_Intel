## 2024-04-27 - OpenCV Image Preprocessing Order
**Learning:** For optimal OpenCV image preprocessing performance, resizing images (`cv2.resize`) before applying color space transformations (`cv2.cvtColor`) significantly reduces the number of processed pixels during the transformation, leading to a large speedup especially for large images.
**Action:** Always check the order of operations in image preprocessing pipelines. Perform resizing or cropping before computationally expensive pixel-wise operations like color conversion.
