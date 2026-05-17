## $(date +%Y-%m-%d) - [Optimizing OpenCV resize and color conversions]
**Learning:** For optimal OpenCV image preprocessing performance, resizing images (`cv2.resize`) before applying color space transformations (`cv2.cvtColor`) significantly reduces the number of processed pixels and is faster.
**Action:** When working with image pipelines, always perform spatial downsampling (resizing) before color-space conversions or pixel-level transformations to minimize computational overhead.
