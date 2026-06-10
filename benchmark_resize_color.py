import cv2
import numpy as np
import time

img = np.random.randint(0, 256, (1080, 1920, 3), dtype=np.uint8)

start = time.time()
for _ in range(1000):
    resized = cv2.resize(img, (224, 224))
    color = cv2.cvtColor(resized, cv2.COLOR_BGR2RGB)
end = time.time()
print(f"Resize then color: {end - start:.4f} seconds")

start = time.time()
for _ in range(1000):
    color = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    resized = cv2.resize(color, (224, 224))
end = time.time()
print(f"Color then resize: {end - start:.4f} seconds")
