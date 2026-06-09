## 2024-06-09 - Faster COCO metadata retrieval
**Learning:** The `pycocotools.coco.COCO.loadImgs` method supports batch retrieval by accepting a list of image IDs, which significantly reduces overhead compared to sequential individual calls in a loop.
**Action:** When extracting data from COCO annotations, always pass lists of IDs to `loadImgs` rather than looping over individual IDs.
