n = input().split()
kq = {}
for i in n:
  k, v = n.split(':')
  if k not in kq:
    kq[k].append(v)
print(kq)
