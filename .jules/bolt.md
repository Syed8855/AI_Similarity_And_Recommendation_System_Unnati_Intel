## 2026-05-26 - OpenCV Image Preprocessing Bottleneck
**Learning:** In Colab environments and similar systems, resizing an image before color conversion (e.g. `cv2.resize` then `cv2.cvtColor`) significantly reduces the number of pixels processed for color transformations, leading to a substantial speedup across data generators, batch processing, and inference.
**Action:** Always resize images to their target dimensions before applying `cv2.cvtColor` when preprocessing for deep learning models.
