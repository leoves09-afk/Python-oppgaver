def add_item(items, item):
    """Legger til en vare i listen hvis den ikke er tom"""
    if item.strip():  # Sjekk at input ikke er tomt
        items.append(item)
    return items


def main():
    items = []
    
    print("Legg inn varer (skriv 'ferdig' når du er klar):")
    
    while True:
        item = input("Vare: ")
        
        if item.lower() == "ferdig":
            break
        
        add_item(items, item)
    
    # Skriv ut resultatet
    print("\n--- Vareliste ---")
    for i, vare in enumerate(items, 1):
        print(f"{i}. {vare}")
    
    print(f"\nAntall varer: {len(items)}")


if __name__ == "__main__":
    main()