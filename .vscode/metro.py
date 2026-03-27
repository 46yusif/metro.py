PIN = "1234"
attempts = 3
balance = 0
borc = 0
operations = []
daily_limit = 100
mode = "normal"
ride_count = 0
total_paid = 0
total_added_today = 0

while attempts > 0:
    user_pin = input("4 reqemli PIN daxil edin: ")
    if user_pin == PIN:
        print("Giris ugurludur!")
        break
    else:
        attempts -= 1
        print("Yanlis PIN. Qalan cehd:", attempts)

if attempts == 0:
    print("Program dayandi")
    exit()


def get_fare():
    global ride_count
    if mode == "student":
        return 0.20
    elif mode == "pension":
        return 0.15

    ride_count += 1
    if ride_count == 1:
        return 0.40
    elif 2 <= ride_count <= 4:
        return 0.36
    else:
        return 0.30


while True:
    print("\n1) Balansi goster")
    print("2) Balans artir")
    print("3) Gedis et")
    print("4) Son emeliyyatlar")
    print("5) Gunluk statistika")
    print("6) Parametrler")
    print("0) Cixis")

    choice = input("Secim: ")

    if choice == "1":
        print("Balans:", balance)

    elif choice == "2":
        amount = float(input("Mebleg daxil et: "))

        if amount <= 0:
            print("Yanlis mebleg")
            continue

        if total_added_today + amount > daily_limit:
            print("Gunluk limit kecildi")
            continue

        if borc > 0:
            if amount >= borc:
                amount -= borc
                borc = 0
            else:
                borc -= amount
                amount = 0

        balance += amount
        total_added_today += amount
        operations.append(("Artirma", amount, balance))

    elif choice == "3":
        fare = get_fare()

        if balance >= fare:
            balance -= fare
            total_paid += fare
            operations.append(("Gedis", fare, balance))
            print("Kecid edildi")

        elif 0.30 <= balance < 0.40:
            print("Tecili kecid edildi")
            balance = 0
            borc += 0.10

        else:
            print("Balans kifayet deyil")

    elif choice == "4":
        n = int(input("Nece emeliyyat gosterilsin?: "))
        print(operations[-n:])

    elif choice == "5":
        print("Gedis sayi:", ride_count)
        print("Umumi odenis:", total_paid)
        print("Bugun artirilan:", total_added_today)

    elif choice == "6":
        print("1) Limit deyis")
        print("2) Rejim deyis")

        sub = input("Secim: ")

        if sub == "1":
            daily_limit = float(input("Yeni limit: "))

        elif sub == "2":
            print("1) Normal")
            print("2) Telebe")
            print("3) Pensiyaci")

            m = input("Secim: ")

            if m == "1":
                mode = "normal"
            elif m == "2":
                mode = "student"
            elif m == "3":
                mode = "pension"

    elif choice == "0":
        print("Program baglandi")
        break

    else:
        print("Yanlis secim")