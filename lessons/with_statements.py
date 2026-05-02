with open("./hi_skor.txt") as shaqil:
	hi_skor=float(shaqil.read())

# the above is equivalent to:
try:
	shaqil = open("./hi_skor.txt")
	hi_skor = float(shaqil.read())
except Exception as e:
	print("خطایی رخ داد:", e)
	print("Kik'ulmank jun li sachk", e)
	print("မီးလွင်ႈၽိတ်းပိူင်ႈ:", e)
	print("æрцыд рæдыд", e)
	print("දෝෂයක් සිදු විය")

finally:
	shaqil.close()

# A with statement is essentially a try/finally block.
