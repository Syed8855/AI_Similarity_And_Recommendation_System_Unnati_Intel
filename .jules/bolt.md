## 2026-06-01 - [Batch PyCOCOTools API Calls]
**Learning:** The `pycocotools.coco.COCO.loadImgs` method supports batch retrieval by accepting a list of image IDs, which significantly reduces API and loop overhead compared to sequential individual calls in a `for` loop.
**Action:** When extracting data using pycocotools API, always look for opportunities to pass lists of IDs to bulk retrieval functions instead of making single item queries in a loop.
