#!/usr/bin/env python3
import sys

def read_packages(filename):
    packages = {}
    with open(filename, 'r') as f:
        for line in f:
            if line.startswith('ii '):
                parts = line.split()
                if len(parts) >= 3:
                    packages[parts[1]] = parts[2]
    return packages

pkg1 = read_packages(sys.argv[1])
pkg2 = read_packages(sys.argv[2])

for pkg in pkg1:
    if pkg in pkg2 and pkg1[pkg] != pkg2[pkg]:
        print(f"{pkg} {pkg1[pkg]} -> {pkg2[pkg]}")
