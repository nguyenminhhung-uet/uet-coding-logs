def uses_only(word: str, available: str) -> bool:
    # Add your code here
  for i in word.lower():
    if i not in available.lower():
      return False
  return True
def uses_all(word: str, required: str) -> bool:
    # Add your code here
  for y in required.lower():
    if y not in word.lower():
      return False
  return True

word = input()
letters = input()
print(uses_only(word, letters))
print(uses_all(word, letters))