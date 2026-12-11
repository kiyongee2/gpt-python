
# 1부터 10까지 출력
for i in range(1, 11):
    print(i)
    
# 1부터 10까지의 합 출력
sum = 0
for i in range(1, 11):
    sum += i
print(sum)

# 1부터 10까지의 홀수의 합
total = 0
for i in range(1, 11):
    if i % 2 == 1:
        total += i
print(total)