n = list(map(int, input().split()))
dai = len(n)
dt = None
for i in range(dai):
  j = i + 1
    if n[i] < n[j]:
      dt = Tang
    elif n[i] > n[j]:
      dt = Giam
    else:
      dt = Vo danh
print(dt)

       
  