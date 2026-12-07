def is_prime_number(x:int) -> bool:
    # Add your code here
  is_prime = True
  if x < 2:
    is_prime = False
  else:
    for i in range(2, int(x ** 0.5) + 1):
      if x % i == 0:
        is_prime = False
    
  return is_prime
x = int(input())
print(is_prime_number(x))