name = input()
ngay, thang, nam = list(map(int, input().split('-')))
year = int(input())
age = year - nam
if age < 0:
  print(f'Caculated age is negative ({age})!')
else:
  tt = {
    'name': name,
    'age': age
  }
  print(tt)
