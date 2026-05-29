# Bolt's Performance Journal

## 2026-05-29 - [Optimize OpenCV Preprocessing Order]
**Learning:** [When applying multiple transformations using OpenCV (e.g., resizing and color space conversion), processing order heavily impacts performance. Running `cv2.cvtColor` on the original high-resolution image processes significantly more pixels than converting after `cv2.resize`.]
**Action:** [Always downsample/resize images to their target dimensions before applying per-pixel operations like color space conversion or normalization to minimize CPU cycles.]
