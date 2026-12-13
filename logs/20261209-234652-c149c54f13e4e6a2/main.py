a = eval(input())
b = eval(input())
kq = dict(a)
for k, v in b.items():
  if k in kq:
    kq[k] += v
  else:
    kq[k] = v

print(kq)
  