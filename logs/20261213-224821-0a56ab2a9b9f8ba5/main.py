n = list(map(int, input().split()))
cd = 0
for i in range(1, len(n) - 1):
  if n[i -1] < n[i] and n[i + 1] < n[i]:
    cd += n[i]
print(cd)
    