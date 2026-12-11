# 구구단 - 한 단
with open("gugu.txt", 'w', encoding="utf-8") as f:
  for i in range(1, 10):
    f.write(f"2 x {i} = {2 * i}\n")
    
# 구구단 전체
with open("gugudan.txt", 'w', encoding="utf-8") as f:
  for i in range(2, 10):
    for j in range(1, 10):
      f.write(f"{i} x {j} = {i * j}\n")
    f.write('\n')
 
# 리스트를 저장하고 다시 리스트로 읽기
fruits = ["사과", "감", "토마토"]
with open("fruits.txt", 'w', encoding="utf-8") as f:
  for fruit in fruits:
    f.write(fruit + '\n')
    
with open("fruits.txt", 'r', encoding="utf-8") as f:
  # print(f.read()) # 모두 읽기
  '''
  lines = []
  for line in f:
    lines.append(line.strip())
  '''
  lines = [line.strip() for line in f]
    
print(lines)

