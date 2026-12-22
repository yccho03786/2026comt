KG = float(input("체중(kg) 입력 >> "))
CM = float(input("키(cm) 입력 >> "))

M = CM / 100
BMI = KG / M ** 2

print("BMI :", BMI)
