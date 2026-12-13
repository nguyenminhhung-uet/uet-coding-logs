n = list(map(int, input().split()))
kq = {}
for i in n:
  kq[i] = kq.get(i, 0) + 1
  print(kq)
print(k for k, v in kq.items() if v == max(kq.values()))
