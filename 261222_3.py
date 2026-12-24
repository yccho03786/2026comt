a = float(input("첫번째 값을 입력하시오. : "))
b = float(input("두번째 값을 입력하시오. : "))
c = float(input("세번째 값을 입력하시오. : "))
pi = 3.14

S_A = a ** 2
R_A = a * b
T_A = 1 / 2 * b * c
P_A = b * c
TZ_A = 1 / 2 * (a + b) * c
RB_A = a * b * c
C_A = a ** 3
CR_A = pi * (b ** 2 - a ** 2)

print("Square의 한변의 길이는", a, "이고", "넓이는", S_A)
print("Rectangle의 가로", a, "세로", b, "이고 넓이는", R_A)
print("Triangle의 밑변의 길이는", b, "높이", c, "이고", "넓이는", T_A)
print("Parallelogram의 밑변의 길이는", b, "높이", c, "이고 넓이는", P_A)
print("Trapezoid의 윗변의 길이는", a, "밑변의 길이는", b, "높이", c, "이고 넓이는", TZ_A)
print("Rectangular Box의 세로", a, "가로", b, "높이", c, "이고 넓이는", RB_A)
print("Cube의 한변의 길이는", a, "이고", "넓이는", C_A)
print("Circular Ring의 작은 원의 반지름의 길이는", a, "큰 원의 반지름의 길이는", b, "이고 넓이는", CR_A)
