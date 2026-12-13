n = int(input())
a = {}
for _ in range(n):
  key, value = input().split()
  value = int(value)
  a[key] = value
K = int(input())
for k, v in a.items():
  if v > K:
    print(k, v)