## 2025-10-31 - OpenCV Image Preprocessing Bottleneck
**Learning:** High-resolution images loaded via OpenCV process unnecessary pixels when applying color space transformations (like BGR to RGB) before being resized.
**Action:** When creating OpenCV image preprocessing pipelines, always apply downscaling/resizing before color space transformations to minimize processed pixels and improve performance.
