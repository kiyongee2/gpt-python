
def set_age(age):
  if age < 0:
    raise ValueError("나이는 0 이상이어야 합니다.")
  print("나이:", age)
  
try:
  set_age(-4)
except ValueError as e:
  print("오류:", e)