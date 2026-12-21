def classifyNumber(n):
    # add your code here
  total = 0
  for i in range(1, n):
    if n % i == 0:
      total += i
      if total == n:
        return 0
      elif total < n:
        return -1
      else:
        return 1
    else:
      return -1

n = int(input())
print(classifyNumber(n))