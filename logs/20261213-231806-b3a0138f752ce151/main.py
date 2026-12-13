name = input()
ngay, thang, nam = list(map(int, input().split('-')))
year = int(input())
age = year - nam
tt = {
  'name': name,
  'age': age
}
print(tt)
