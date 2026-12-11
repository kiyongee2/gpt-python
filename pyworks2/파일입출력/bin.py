
with open("output/cat.jpg", "rb") as src:
  data = src.read()
  
with open("output/cat_copy.jpg", "wb") as dst:
  dst.write(data)
  
print("복사 완료, 크기:", len(data), "바이트")