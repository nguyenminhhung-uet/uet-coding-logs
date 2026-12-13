ds = list(input().split())
k = {}
for i in ds:
  if i in k:
    k{i} += 1
  else:
    k{i} = 1
print(k)