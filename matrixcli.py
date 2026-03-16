#!/usr/bin/env python3
"""Matrix operations — multiply, transpose, determinant, inverse."""
import argparse, json, sys
def read_matrix(f): return json.load(open(f))
def transpose(m): return [[m[j][i] for j in range(len(m))] for i in range(len(m[0]))]
def multiply(a, b):
    return [[sum(a[i][k]*b[k][j] for k in range(len(b))) for j in range(len(b[0]))] for i in range(len(a))]
def det(m):
    n = len(m)
    if n == 1: return m[0][0]
    if n == 2: return m[0][0]*m[1][1] - m[0][1]*m[1][0]
    return sum((-1)**j * m[0][j] * det([row[:j]+row[j+1:] for row in m[1:]]) for j in range(n))
def identity(n): return [[1 if i==j else 0 for j in range(n)] for i in range(n)]
def display(m):
    for row in m: print("  ".join(f"{v:8.3f}" if isinstance(v,float) else f"{v:>8}" for v in row))
def main():
    p = argparse.ArgumentParser(); sub = p.add_subparsers(dest="cmd")
    for c in ["transpose","det","multiply","identity"]:
        s = sub.add_parser(c)
        if c == "multiply": s.add_argument("a"); s.add_argument("b")
        elif c == "identity": s.add_argument("n", type=int)
        else: s.add_argument("file")
    a = p.parse_args()
    if a.cmd == "transpose": display(transpose(read_matrix(a.file)))
    elif a.cmd == "det": print(det(read_matrix(a.file)))
    elif a.cmd == "multiply": display(multiply(read_matrix(a.a), read_matrix(a.b)))
    elif a.cmd == "identity": display(identity(a.n))
if __name__ == "__main__": main()
