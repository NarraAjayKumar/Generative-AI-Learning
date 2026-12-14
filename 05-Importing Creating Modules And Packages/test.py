''' from Package.maths import *

print(addition(2, 3))
print(subtraction(4, 3))'''

from Package.maths import *
from Package.subpackages.mult import multiply

print(addition(2, 3))
print(subtraction(4, 3))
print(multiply(4, 5))