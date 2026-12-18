# https://www.youtube.com/watch?v=sbgWtwNoRe0
# How does Python compress a string? Part 1
# Import the zlib module
# It will perform 
#  the compression
#  and decompression 
#  of the string
import zlib
# import the random module
#  to generate our data
import random
# import the string module
#  to generate our data
import string   
# Cobble up a big long 
# random
# string of data, 
#  and then compress it.
# We won't print 
#  the original string, 
#  because it is too long.
data = ''.join(random.choices(string.ascii_letters + string.digits, k=100000))
data_comp = zlib.compress(data.encode())
#print(f"original data is {data}")
print(f"it is of type {type(data)}")
print(f"it is {len(data)} bytes")
#print(f"compressed data is {data_comp}")
print(f"it is of type {type(data_comp)}")
print(f"it is {len(data_comp)} bytes")
# We can decompress the data 
#  to get back 
#  the original string.
new = zlib.decompress(data_comp).decode()
#print(f"uncompressed data is {new}")
print(f"uncompressed data is of type {type(new)}")
print(f"it is {len(new)} bytes")
# What if we compress 
#  a single character?  
#  Let's see what happens.
data = "x"
data_comp = zlib.compress(data.encode())
print(f"original data is {data}")
print(f"it is of type {type(data)}")
print(f"it is {len(data)} bytes")
print(f"compressed data is {data_comp}")
print(f"it is of type {type(data_comp)}")
print(f"it is {len(data_comp)} bytes")
# We can decompress the data 
# to get back the original string.
new = zlib.decompress(data_comp).decode()
print(f"uncompressed data is {new}")
print(f"it is of type {type(new)}")
print(f"it is {len(new)} bytes")
# So, we see that compressing 
#  a single character actually
#  makes it larger, 
#  due to the overhead 
#  of the compression algo.
# What if we compress 
#  a repeating string
#  of single character?  
#  Let's see what happens.
# Here's 100,000 characters of "A"
data = "A" * 100000
data_comp = zlib.compress(data.encode())
#print(f"original data is {data}")
print(f"it is of type {type(data)}")
print(f"it is {len(data)} bytes")
#print(f"compressed data is {data_comp}")
print(f"it is of type {type(data_comp)}")
print(f"it is {len(data_comp)} bytes")
# We can decompress the data 
# to get back the original string.
new = zlib.decompress(data_comp).decode()
#print(f"uncompressed data is {new}")
print(f"it is of type {type(new)}")
print(f"it is {len(new)} bytes")
# So, we see that compressing 
#  a repeated single character
#  actually makes it 
#  very small, due to the 
#  intelligence of the 
#  compression algorithm.
