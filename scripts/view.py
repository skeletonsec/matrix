#!/usr/bin/env python3
import sys
with open(sys.argv[1] if len(sys.argv) > 1 else "grid.txt") as f:
    print(f.read())
