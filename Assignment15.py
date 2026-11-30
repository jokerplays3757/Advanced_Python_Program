import gc
import tracemalloc

class Box:
    def __init__(self, x):
        self.data = [x] * 10000
        self.link = None

def make_obj():
    a = Box(1)
    b = Box(2)
    a.link = b
    b.link = a

gc.disable()
tracemalloc.start()

for i in range(100):
    make_obj()

m1, p1 = tracemalloc.get_traced_memory()
print("Memory before gc:", m1, "bytes")

c = gc.collect()
print("Objects collected:", c)

m2, p2 = tracemalloc.get_traced_memory()
print("Memory after gc:", m2, "bytes")
print("Memory freed:", m1 - m2, "bytes")

tracemalloc.stop()