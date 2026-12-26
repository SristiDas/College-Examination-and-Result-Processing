internal = float(input("Enter internal marks (out of 30): "))
practical = float(input("Enter practical marks (out of 20): "))
external = float(input("Enter external marks (out of 50): "))
attendance = float(input("Enter attendance percentage: "))

if internal < 0 or internal > 30:
    print("Invalid internal marks")

elif practical < 0 or practical > 20:
    print("Invalid practical marks")

elif external < 0 or external > 50:
    print("Invalid external marks")

elif attendance < 0 or attendance > 100:
    print("Invalid attendance percentage")

elif attendance < 75:
    print("Result: Detained")

else:

    if internal >= 12 and practical >= 8 and external >= 20:

        total = internal + practical + external

        print("Total marks:", total, "/ 100")

        if total >= 90:
            grade = "A+"

        elif total >= 80:
            grade = "A"

        elif total >= 70:
            grade = "B"

        elif total >= 60:
            grade = "C"

        elif total >= 50:
            grade = "D"

        else:
            grade = "E"

        print("Grade:", grade)
        print("Result: Pass")

    else:
        print("Result: Fail")
        print("Reason: Minimum marks not obtained in every component")

print()
