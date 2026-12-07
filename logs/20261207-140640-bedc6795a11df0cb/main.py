def sum_of_digits(n: int) -> int:
    # Add your code here
  tong = 0
  i = 0
  while n >= 1:
    i = n % 10
    tong += i
    n //= 10
    
  return tong  

n = int(input())
print(sum_of_digits(n))