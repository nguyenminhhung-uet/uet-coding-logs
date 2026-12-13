ds = list(map, int(input())
n = len(ds)
for i in (n + 1):
  for f in (i + 1, n + 1):
    if ds[i] == ds[f]:
      ds.remove[f]
print(ds)