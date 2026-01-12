#!/usr/bin/env python3

import sys

x = int(sys.argv[1])

hours = x // 3600
x = x % 3600
minutes = x // 60
x = x % 60

print(f"{hours}h{minutes}m{x}s")
