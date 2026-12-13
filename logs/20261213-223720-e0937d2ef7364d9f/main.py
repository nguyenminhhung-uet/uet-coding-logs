n = list(map(int, input().split()))
dai = len(n)

for i in range(dai - 1):
  j = i + 1
  if n[i] < n[j]:
    print('Tang')
  elif n[i] > n[j]:
    print('Giam')
  else:
    print('Vo danh')
     

       
  