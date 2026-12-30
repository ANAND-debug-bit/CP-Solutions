#!/bin/python3

import math
import os
import random
import re
import sys



if __name__ == '__main__':
    n = int(input().strip())

i=1
while i in range(1,11):
    s = i*n
    print(f"{n} x {i} = {s}")
    i+=1
