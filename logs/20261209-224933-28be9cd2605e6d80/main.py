n = input().split()
kq = {}
for i in n:
  k, v = i.split(':')
  if k not in kq:
    kq[k] = []
  kq[k].append(v)
print(kq)
