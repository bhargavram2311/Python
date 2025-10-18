def get_day_name(day_number):
    days=["sunday","monday","tuesday","wednesday","thursday","friday","saturday"]
    if 1<=day_number<=7:
        return days[day_number-1]
    else:
        return("Invalid")
day_num=int(input("Enter the number::"))
print("Day:",get_day_name(day_num))