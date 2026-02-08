def calcualte_bmi(weight , height):
    bmi = weight / (height * height)
    return bmi

def get_status(bmi):
    if bmi < 18.5:
        return "Underweight"
    elif bmi < 25:
        return "Normal"
    elif bmi < 30:
        return "Overweight"
    else:
        return "Obese"
    
print("=== BMI CALCULATOR ===")

w = float(input("Enter weight (Kg): "))
h = float(input("Enter height (m): "))

if w <= 0 or h <= 0:
    print("Invalid input!")
    exit()

bmi_value = calcualte_bmi(w ,h)
status = get_status(bmi_value)

print("\nYour BMI is:", round(bmi_value , 2))
print("Status: ", status)