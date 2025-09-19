# DIFFERENT WAYS TO IMPORT MODULES

# Import the whole module
import math

# Lets put it to use

print(math.sqrt(9))   # 3.0
# - This shortens the module name, this is common with libraries like numpy, pandas, etc


# 1. import as an alias
import math as m

# lets put it to use
print(m.sqrt(25))  # 5

# # 3. Import specific functions or variables

# from math import sqrt, pie 

# print(sqrt(36))
# print(pie)

# # -here you dont need the prefix math anymore

# import everything from the module
from math import *
print(sqrt(49))     # 7.0
print(pi)           # 3.141592653589793

