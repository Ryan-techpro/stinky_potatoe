# VOCAB

	# EXCEPTION: an error
	# RAISE: to throw an exception

	# TRY: to attempt to run code that may cause an exception
	# EXCEPT: to handle the exception if it occurs
	# FINALLY: to run code after try/except regardless of whether an exception occurred

# raise: PANIC!!!
# IsADirectoryError: What to panic about
# ("The file path is a directory, not a file."): The message that explains what to panic about

def really_important_function_that_needs_to_happen():
	print("This function is really important!")

# a = 15
# b = 0

# try:
# 	print(a/b)
# except ZeroDivisionError as e:
# 	print("You can't divide by zero, you goose goose!")
# except TypeError as e:
# 	print("You can only divide numbers, not other types!")
# except Exception as e:
# 	print(f"An unexpected error occurred: {e}")
# finally:
# 	really_important_function_that_needs_to_happen()

class OutOfBananasError(BaseException):
	pass

def eat_banana(banana_count):
	if banana_count <= 0:
		raise OutOfBananasError("No bananas left to eat!")
	else:
		print("Yum! Eating a banana.")


try:
	eat_banana(0)
except OutOfBananasError as e:
	print(e)
finally:
	really_important_function_that_needs_to_happen()
