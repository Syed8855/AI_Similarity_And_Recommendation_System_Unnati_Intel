import random
import time
import numpy as np

# Create a list of 200 items, and we want to pick one while excluding a specific item.
items = list(range(200))
exclude_item = 42

def rejection_sampling(items, exclude_item):
    while True:
        idx = random.choice(items)
        if idx != exclude_item:
            return idx

def list_comp_sampling(items, exclude_item):
    return random.choice([i for i in items if i != exclude_item])

def np_rejection_sampling(items, exclude_item):
    while True:
        idx = np.random.choice(items)
        if idx != exclude_item:
            return idx

def np_list_comp_sampling(items, exclude_item):
    return np.random.choice([i for i in items if i != exclude_item])

n_iterations = 100000

start = time.time()
for _ in range(n_iterations):
    list_comp_sampling(items, exclude_item)
end_list_comp = time.time() - start

start = time.time()
for _ in range(n_iterations):
    rejection_sampling(items, exclude_item)
end_rejection = time.time() - start

start = time.time()
for _ in range(n_iterations):
    np_list_comp_sampling(items, exclude_item)
end_np_list_comp = time.time() - start

start = time.time()
for _ in range(n_iterations):
    np_rejection_sampling(items, exclude_item)
end_np_rejection = time.time() - start

print(f"random list comprehension time: {end_list_comp:.4f}s")
print(f"random rejection sampling time: {end_rejection:.4f}s")
print(f"Improvement: {(end_list_comp - end_rejection) / end_list_comp * 100:.2f}%\n")

print(f"np list comprehension time: {end_np_list_comp:.4f}s")
print(f"np rejection sampling time: {end_np_rejection:.4f}s")
print(f"Improvement: {(end_np_list_comp - end_np_rejection) / end_np_list_comp * 100:.2f}%\n")

# Mix comparison
print(f"Improvement over np list comp: {(end_np_list_comp - end_rejection) / end_np_list_comp * 100:.2f}%")
