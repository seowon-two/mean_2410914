numbers = []

for i in range(5):
    num = input("숫자 입력: ")
    numbers.append(num)

sum = 0
for n in numbers:
    n=int(n)
    sum += n

print("평균:", sum / len(numbers))