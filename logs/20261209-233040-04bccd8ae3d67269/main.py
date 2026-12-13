n = list(map(int, input().split()))
k ={'positives':0, 'negatives':0, 'zeros':0}
for i in n:
  if i > 0:
    k['positives'] += 1
  if i < 0:
    k['negatives'] += 1
  if i == 0:
    k['zeros'] += 1
print(k)
