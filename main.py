
print("Bill Split Calculator / Kalkulator Podzialu Rachunku")
print("---------------------------------------------------")
print("Choose your language / Wybierz jezyk:")
print("1. English")
print("2. Polski")

language = input()

while language not in ["1", "2"]:
    print("Invalid choice / Nieprawidlowy wybor.")
    language = input()

if language == "1":
    print("Enter the bill amount ($):")
else:
    print("Podaj kwote rachunku ($):")

bill_amount = float(input())

if language == "1":
    print("Enter the tip percentage (%):")
else:
    print("Podaj procent napiwku (%):")

tip_percentage = float(input())

if language == "1":
    print("Enter the number of people:")
else:
    print("Podaj liczbe osob:")

num_people = int(input())

while num_people <= 0:
    if language == "1":
        print("Number of people must be greater than 0. Try again:")
    else:
        print("Liczba osob musi byc wieksza od 0. Sprobuj ponownie:")

    num_people = int(input())

tip_amount = (tip_percentage / 100) * bill_amount
total_amount = bill_amount + tip_amount
amount_per_person = total_amount / num_people

print("---------------------")

if language == "1":
    print(f"Total (including tip): ${total_amount:.2f}")
    print(f"Each person pays: ${amount_per_person:.2f}")
else:
    print(f"Calkowita kwota (z napiwkiem): ${total_amount:.2f}")
    print(f"Kwota na osobe: ${amount_per_person:.2f}")

print("---------------------")

if language == "1":
    print("Thank you for using Bill Split Calculator!")
    input("Press any key and Enter to exit...")
else:
    print("Dziekujemy za skorzystanie z Kalkulatora Podzialu Rachunku!")
    input("Nacisnij dowolny przycisk i Enter, aby zakonczyc...")
