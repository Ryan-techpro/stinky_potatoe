import time,random

hi_skor=0

def reaction_time():
	ready = input("R U READY?")
	if ready=="no":
		print ("ok then bye")
		return

	print ("ok")
	print ("3,")
	time.sleep(1)
	print ("2,")
	time.sleep(1)
	print ("1,")
	time.sleep(1)
	print ("GOOO!!")
	time.sleep(random.randint(6,17))
	print ("press NOW!:)")
	start=time.perf_counter()
	input()
	end=time.perf_counter()
	print(f"it took U {end-start:.4f} seconds")

	with open("./hi_skor.txt") as shaqil:
		hi_skor=float(shaqil.read())

	if end-start < hi_skor:
		with open("./hi_skor.txt","w") as shaqil:

			hi_skor = end-start
			shaqil.write(str(hi_skor))
			print("yay U got a new hi skor")

	print (f"your hi skor is {hi_skor:.4f}")

#print ("spam hi pls")
if __name__=="__main__": reaction_time()