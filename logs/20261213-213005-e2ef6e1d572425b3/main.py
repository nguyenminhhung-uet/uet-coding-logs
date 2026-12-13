ds = list(map(int, input().split()))
chan = []
le = []
for i in ds:
  if i % 2 == 0:
    chan[i] += 1
  else:
    le[i] += 1
print(tuple(chan))
print(tuple(le))