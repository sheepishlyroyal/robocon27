import time
from robocon.brain import IO, INPUT_PULLUP

I = IO()
I.gpio[0].mode = INPUT_PULLUP

start = time.time()
for _ in range(2000):
    I.gpio[0].digital
print("Reads per second:", round(2000 / (time.time() - start)))
