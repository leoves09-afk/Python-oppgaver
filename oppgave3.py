import random

# Generer et hemmelig tall mellom 1 og 100
hemmelig_tall = random.randint(1, 100)
forsok = 0
maks_forsok = 7

print("Velkommen til gjettespillet!")
print(f"Gjett et tall mellom 1 og 100. Du har {maks_forsok} forsøk.")

while forsok < maks_forsok:
    forsok += 1
    
    try:
        gjett = int(input(f"\nForsøk {forsok}/{maks_forsok}: Hva er tallet? "))
    except ValueError:
        print("Vennligst skriv inn et gyldig tall!")
        forsok -= 1
        continue
    
    if gjett == hemmelig_tall:
        print(f"🎉 Riktig! Du gjetter riktig på forsøk {forsok}!")
        break
    elif gjett < hemmelig_tall:
        print("For lavt!")
    else:
        print("For høyt!")
else:
    print(f"\n❌ Game over! Det hemmelige tallet var {hemmelig_tall}.")