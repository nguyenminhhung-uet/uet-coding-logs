n = list(map(int, input().split()))
kq = {}
for i in n:
  kq[i] = kq.get(i, 0) + 1
so = next(min(k) for k, v in kq.items() if v == max(kq.values()))
print(so)
