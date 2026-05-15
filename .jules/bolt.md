## 2026-05-15 - Batched pycocotools loadImgs Optimization
**Learning:** The `pycocotools.coco.COCO.loadImgs` method supports batch retrieval by accepting a list of image IDs, which significantly reduces overhead compared to sequential individual calls in a loop.
**Action:** When working with the COCO API or similar metadata loaders in performance-critical data preparation loops, always check if the API supports batched retrieval of metadata to eliminate N+1 query bottlenecks.
