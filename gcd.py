#!/usr/bin/env python3
import sys
import math

def main():
    if len(sys.argv) != 3:
        print("Usage: gcd.py <a> <b>")
        sys.exit(1)
    a = int(sys.argv[1])
    b = int(sys.argv[2])
    result = math.gcd(a, b)
    print(f"gcd({a}, {b}) = {result}")

if __name__ == "__main__":
    main()
