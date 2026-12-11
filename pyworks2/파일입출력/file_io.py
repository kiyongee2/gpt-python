
f = open("file1.txt", 'w', encoding="utf-8")
f.write("안녕하세요\n");
f.write("256")
f.close()

f = open("file1.txt", 'a', encoding="utf-8")
f.write("한 줄 더 추가\n")
f.close()

f = open("file1.txt", 'r', encoding="utf-8")
print(f.read())
f.close()

try:
  f = open("file1.txt", 'r', encoding="utf-8")
  print(f.read())
except FileNotFoundError:
  print("파일이 존재하지 않습니다.")
finally:
  f.close()

