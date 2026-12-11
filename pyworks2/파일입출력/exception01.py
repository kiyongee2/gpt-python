# 다중 예외 처리
try:
  num = int(input("Enter a number: "))
  print(10 / num)
except ZeroDivisionError:
  print("0으로 나눌 수 없습니다.")
except ValueError:
  print("숫자만 입력하세요")

