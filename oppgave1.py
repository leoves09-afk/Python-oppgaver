# Spør om navn, kallenavn og favorittpill
navn = input("Hva er navnet ditt? ")
kallenavn = input("Hva er kallenavnet ditt? ")
favorittpill = input("Hva er favorittspilet ditt? ")

# F-string med profilbeskrivelsel
profiltekst = f"Hei, jeg heter {navn} og kallenavnet er {kallenavn}. Favorittspilet mitt er {favorittpill}!"

print("\nProfilteksten din:")
print(profiltekst)

# Spør om alder og beregn alder etter 5 år
alder = int(input("\nHvor gammel er du nå? "))
nyalder = alder + 5

print(f"Om 5 år vil du være {nyalder} år gammel.")