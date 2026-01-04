# print('hello python')
# print(100)
# name= "김효진"
# age = 20
# sentence = f"{name}은 {age}살 입니다."

# print(sentence)
# sentence = f"내년이 되면 {age+1}살 입니다."
# print(sentence)

# is_male=True

# a = [1,2,3]
# a.append(4)
# print(a)

# b = [1,2,3]
# b.append(4)
# print(b)

# b= 1,2,3
# b =list(b)
# b.append(4)
# print(b)

# name = input()
# print(name)

# name= input("이름을 입력하세요")
# print(name)

# age = input()
# print(age)
# print(type(age)) 

# age=int(input())
# print(age)
# print(type(age))

word1 = "hello"
word2 = 'python'

# print(word1)
# print()
# print(word2)

# word3= 'happy'

# print(word1,word2,word3)

# print("hello world","!")

# print("hello world", end="!" ) 

# print("hello world", end="love you")

# a=4
# b=2
# print(a/b)

# print(a//b)

# print(a%b)

# print(a ** b)

# c=0

# print(a/c)

# print(2 != 5)

# b = [2,3,4,5
# if b == (1, 2, 3):
#     print("정확한 값입니다")
# else:
#     print("다른 값입니다.")

# if True:
#     print("조건이 참 입니다.")

# number =3

# if number % 2 ==1:
#     print(f'{number}은 홀수입니다.')

# name  = ""
# if not name:
#     print("이름이 비었습니다")

# name = input("이름 입력: ") 
# if not name: 
#     print("이름을 입력하세요")
# else:
#     print(f"당신의 이름은 {name}입니다.")

# names = ["kylie","alex","justin"]
# for name in names:
#     print(f"안녕하세요! {name}!") -> #어렵게 생각할 필요 없이, 리스트 names의 원소들을 하나씩 뽑아서 name이라는 변수에 할당한다고 생각하면 된다.

# word = 'PYTHON'
# for character in word:
#     print(word)
    
# numbers = [1,2,3,4,5,6,7,8,9,10]
# evens = []
# for number in numbers:
#     if number % 2 == 0:
#         evens.append(number)
# print(evens)

# for i in range(3):
#     print("안녕")

# names = ["james", "meams", "hens"]

# for i in range(len(names)):
#     print(names[i])

# numbers = [1,2,3,4,5]

# for number in numbers:
#     print(number)
#     if number == 3:
#         print("반복을 종료합니다.")
#         break

# numbers = [1,2,3,4,5]
# target = 3

# for num in numbers:
#     if num == target:
#         print(f"{target}을(를) 찾았습니다!")
#          break
# else:
#     print(f"{target}을(를) 찾지 못했습니다.")

# numbers = [1,2,3,4,5]
# odds = []
# for number in numbers:
#     if number % 2 == 0:
#         continue #아래를 실행하지 않고 다음 반복으로 넘어감
#     else:
#         odds.append(number)
# print(odds)

numbers = [1,2,3,4,5]
for number in numbers:
    print(number)
    if number == 3:
        pass