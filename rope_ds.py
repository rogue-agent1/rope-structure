#!/usr/bin/env python3
"""rope_ds - Rope data structure for efficient text editing."""
import sys, time

class Rope:
    def __init__(self, text='', left=None, right=None):
        self.left, self.right = left, right
        self.text = text if not left else ''
        self.weight = len(text) if not left else left.length()
    def length(self):
        if self.text is not None and not self.left: return len(self.text)
        l = self.left.length() if self.left else 0
        r = self.right.length() if self.right else 0
        return l + r
    def index(self, i):
        if not self.left: return self.text[i]
        if i < self.weight: return self.left.index(i)
        return self.right.index(i - self.weight)
    def concat(self, other):
        return Rope(left=self, right=other)
    def split(self, i):
        if not self.left:
            return Rope(self.text[:i]), Rope(self.text[i:])
        if i < self.weight:
            ll, lr = self.left.split(i)
            return ll, Rope(left=lr, right=self.right)
        elif i > self.weight:
            rl, rr = self.right.split(i - self.weight)
            return Rope(left=self.left, right=rl), rr
        return self.left, self.right or Rope('')
    def insert(self, i, text):
        l, r = self.split(i)
        return l.concat(Rope(text)).concat(r)
    def delete(self, i, j):
        l, _ = self.split(i)
        _, r = self.split(j)
        return l.concat(r)
    def to_string(self):
        if not self.left: return self.text
        l = self.left.to_string() if self.left else ''
        r = self.right.to_string() if self.right else ''
        return l + r

def demo():
    r = Rope("Hello, World!")
    print(f"Original: {r.to_string()} (len={r.length()})")
    r = r.insert(7, "Beautiful ")
    print(f"Insert:   {r.to_string()}")
    r = r.delete(7, 17)
    print(f"Delete:   {r.to_string()}")
    print(f"Index[0]: {r.index(0)}, Index[5]: {r.index(5)}")

def bench(n=100000):
    r = Rope("x" * 1000)
    start = time.time()
    for i in range(n):
        r = r.insert(r.length()//2, "a")
    print(f"  {n:,} middle inserts: {(time.time()-start)*1000:.0f}ms, len={r.length()}")

def main():
    args = sys.argv[1:]
    if not args or args[0] == 'demo': demo()
    elif args[0] == 'bench': bench(int(args[1]) if len(args)>1 else 10000)

if __name__ == '__main__': main()
