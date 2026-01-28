try:
    poengsum = int(input("Skriv inn poengsum (0–100): "))
    
    # Valider input
    if poengsum < 0 or poengsum > 100:
        print("Feil: Poengsum må være mellom 0 og 100")
    else:
        # Bestem karakter basert på poengsum
        if poengsum < 35:
            karakter = 1
        elif poengsum < 50:
            karakter = 2
        elif poengsum < 65:
            karakter = 3
        elif poengsum < 80:
            karakter = 4
        elif poengsum < 90:
            karakter = 5
        else:
            karakter = 6
        
        print(f"Poengsum: {poengsum} -> Karakter: {karakter}")

except ValueError:
    print("Feil: Du må skrive inn et helt tall")