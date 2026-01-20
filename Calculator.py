while True:
    print("\nاختر العملية:")
    print("1- جمع")
    print("2- طرح")
    print("3- ضرب")
    print("4- قسمة")
    print("5- خروج")

    choice = input("أدخل رقم العملية: ")

    if choice == "5":
        print("تم إنهاء البرنامج.")
        break

    num1 = float(input("أدخل الرقم الأول: "))
    num2 = float(input("أدخل الرقم الثاني: "))

    if choice == "1":
        result = num1 + num2
        print("النتيجة =", result)

    elif choice == "2":
        result = num1 - num2
        print("النتيجة =", result)

    elif choice == "3":
        result = num1 * num2
        print("النتيجة =", result)

    elif choice == "4":
        if num2 != 0:
            result = num1 / num2
            print("النتيجة =", result)
        else:
            print("خطأ: لا يمكن القسمة على صفر")

    else:
        print("خيار غير صحيح، حاول مرة أخرى.")