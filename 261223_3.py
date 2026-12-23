# CT 문제 정의
# N*N*N로 구성된 큐브의 보이는 면에 스티커를 붙이기 위한 스티커 개수 찾기

# 핵심 아이디어 작성
# N*N*N로 구성된 큐브의 단위큐브의 개수 구하기
# N*N*N로 구성된 큐브의 단위큐브의 총 면수 구하기
# N*N*N로 구성된 큐브의 단위큐브의 숨겨진 면수 구하기
# N*N*N로 구성된 큐브의 단위큐브의 총 면수에서 숨겨진 면수의 차로 스티커를 붙일 수 있는 보이는 면수 구하기

n = int(input("n*n*n에서 n의 값 입력 : "))

Num = n ** 3
aNum = Num * 6
haNum = 8 * 3 + (n - 2) * 12 * 4 + ((n - 2) ** 2) * 6 * 5 + ((n - 2) ** 3) * 6
stick = aNum - haNum

cube = str(n) + "*" + str(n) + "*" + str(n)
s_Num = str(Num)
s_aNum = str(aNum)
s_haNum = str(haNum)
s_stick = str(stick)

print(cube, "로 구성된 큐브의 전체 개수는", s_Num + "개 입니다.")
print(cube, "로 구성된 큐브의 전체 조각의 면수는", s_aNum + "개 입니다.")
print(cube, "로 구성된 큐브의 숨겨진 조각의 면수는", s_haNum + "개 입니다.")
print(cube, "로 구성된 큐브의 보이는 면에 스티커를 붙이기 위한 스티커의 개수는", s_stick + "개 입니다.")
