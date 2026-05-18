
## $(date +%Y-%m-%d) - [Optimize OpenCV preprocessing order]
**Learning:** Color space conversion (`cv2.cvtColor`) is an O(N) operation based on the number of pixels. In standard image preprocessing pipelines where high-resolution images are converted to target ML sizes (like 224x224), doing the color conversion *before* resizing forces the CPU to process millions of unnecessary pixels.
**Action:** Always resize images to their target dimensions before applying operations that apply per-pixel independently (like `cv2.cvtColor`) to dramatically decrease processed pixel count and overhead.
