def is_isomorphic(a: str, b: str) -> bool:
    # Add your code here
  if len(a) != len(b):
    return False
  n = len(a)
  for i in range(n):
    for j in range(i + 1, n):
      giong_a = (a[i] == a[j])
      giong_b = (b[i] == b[j])
      if giong_a != giong_b:
        return False
  return True
      
  

a, b = input().split()
print(is_isomorphic(a, b))