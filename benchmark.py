import cv2
import numpy as np
import time

# Create a dummy large image (e.g., 800x600)
large_image = np.random.randint(0, 256, (600, 800, 3), dtype=np.uint8)

def process_original(img):
    img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    img = cv2.resize(img, (224, 224))
    return img

def process_optimized(img):
    img = cv2.resize(img, (224, 224))
    img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    return img

n_iterations = 1000

start = time.time()
for _ in range(n_iterations):
    process_original(large_image)
end_original = time.time() - start

start = time.time()
for _ in range(n_iterations):
    process_optimized(large_image)
end_optimized = time.time() - start

print(f"Original time: {end_original:.4f}s")
print(f"Optimized time: {end_optimized:.4f}s")
print(f"Improvement: {(end_original - end_optimized) / end_original * 100:.2f}%")
