n = int(input())
a = {}
for _ in range(n):
  key, value = input().split()
  value = int(value)
  a[key] = value
K = int(input())
b = {}
for k, v in a.items():
  if v > K:
    b[k] = v
if b == {}:
  print('EMPTY')
else:
  c = dict(sorted(b.items()))
  for k, v in c.items():
    print(k, v)
  