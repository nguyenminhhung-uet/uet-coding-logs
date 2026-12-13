a = eval(input())
b = eval(input())
kq = {}
for m, n in a.items():
  kq[m] = n
for k, v in kq.items():  
  for p, q in b.items():
    if p == k:
      kq[p] += q
    else:
      kq[p] = q
print(kq)
  