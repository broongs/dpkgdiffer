#!/usr/bin/env python3
import sys
import os

def read_packages(filename):
    packages = {}
    with open(filename, 'r') as f:
        for line in f:
            if line.startswith('ii '):
                parts = line.split()
                if len(parts) >= 3:
                    packages[parts[1]] = parts[2]
    return packages

if len(sys.argv) != 3:
    print("Синтаксис: python3 dpkgdiffer.py dpkg1.log dpkg2.log")
    sys.exit(1)

file1 = sys.argv[1]
file2 = sys.argv[2]
pkg1 = read_packages(file1)
pkg2 = read_packages(file2)

file1_name = os.path.basename(file1)
file2_name = os.path.basename(file2)

print(f"\033[1mСравнение пакетов: {file1_name} и {file2_name}\033[0m")
print()
print(f"{'Пакет':<40} {'Версия в ' + file1_name:<35} {'Версия в ' + file2_name:<35}")
print("=" * 110)

changes_found = False
for pkg in sorted(pkg1.keys()):
    if pkg in pkg2 and pkg1[pkg] != pkg2[pkg]:
        print(f"{pkg:<40} {pkg1[pkg]:<35} {pkg2[pkg]:<35}")
        changes_found = True

if not changes_found:
    print("Различий в версиях пакетов не найдено.")
else:
    print(f"\nВсего пакетов с разными версиями: {sum(1 for pkg in pkg1 if pkg in pkg2 and pkg1[pkg] != pkg2[pkg])}")
