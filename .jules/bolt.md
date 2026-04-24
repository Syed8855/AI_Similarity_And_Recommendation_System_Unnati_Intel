## 2023-10-27 - OpenCV Image Preprocessing Performance
**Learning:** Converting the color space of a high-resolution image using `cv2.cvtColor` is computationally expensive. When preprocessing images for models (which typically require smaller resolutions like 224x224), resizing the image *before* converting its color space significantly reduces the number of pixels processed.
**Action:** Always resize images to their target dimensions before applying color space transformations (like BGR to RGB) or other pixel-wise operations to optimize performance.
