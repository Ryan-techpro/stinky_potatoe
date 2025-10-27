import time,random
time.sleep(random.randint(6,17))
print ("press NOW!:)")
start=time.perf_counter()
input()
end=time.perf_counter()
print(f"it took U {end-start:.3f} seconds")