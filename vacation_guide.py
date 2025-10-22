from random import choice
import json

# Läs in städerna från JSON-filen
with open('cities.json', 'r', encoding='utf-8') as file:
    cities = json.load(file)

# Frågorna som användaren får svara på
questions = [
    {"text": "Vill du ha mycket sol och värme?", "property": "sun"},
    {"text": "Vill du ha tillgång till strand?", "property": "beach"},
    {"text": "Vill du ha berg i närheten?", "property": "mountains"},
    {"text": "Vill du kunna åka skidor?", "property": "ski"},
    {"text": "Vill du kunna surfa?", "property": "surf"},
    {"text": "Är kultur och sevärdheter viktigt?", "property": "culture"}
]

running = True
total_trips = 0

# While-loopen håller programmet igång
while running:
    print("\n" + "="*50)
    print("🌍 SEMESTERGUIDE - Hitta din perfekta semesterstad!")
    print("="*50)
    print("\nSvara på frågorna så hittar vi din drömdestination!")
    
    # Användaren preferenser
    preferences = {}
    
    # For-loopen går igenom alla frågor
    for question in questions:
        print(f"\n{question['text']}")
        answer = input("Svar (ja/nej): ")
        
        # If-sats som kontrollerar svaret och sparar preferensen
        if answer.lower() == "ja":
            preferences[question['property']] = True
        else:
            preferences[question['property']] = False
    
    # Hitta matchande semester städer
    print("\n🔍 Söker efter perfekta städer...")
    matching_cities = []
    
    # For-loopen går igenom alla semester städer
    for city in cities:
        points = 0
        max_points = 0
        
        # For-loopen räknar poäng baserat på matchning
        for property_name, value in preferences.items():
            max_points += 1
            # If-sats som kollar om stadens egenskap matchar användarens val
            if city[property_name] == value:
                points += 1
        
        # Beräkna matchningsprocent
        percent = (points / max_points) * 100
        
        # If-sats som lägger till städer med minst 60% matchning
        if percent >= 60:
            matching_cities.append({"name": city["name"], "percent": percent})
    
    # Visa resultat
    print(f"\n✨ Hittade {len(matching_cities)} städer som matchar dina önskemål!\n")
    
    # If-sats som kontrollerar om vi hittade några semester städer
    if len(matching_cities) > 0:
        # Sortera städer efter matchning (högst först)
        matching_cities.sort(key=lambda x: x["percent"], reverse=True)
        
        print("🏆 Bästa matchningarna:")
        # For-loopen visar alla matchande städer
        for i, city in enumerate(matching_cities, 1):
            print(f"{i}. {city['name']} - {city['percent']:.0f}% matchning")
        
        # Slumpa fram en rekommendation
        recommendation = choice(matching_cities)
        print(f"\n🎯 Vår rekommendation: {recommendation['name']}!")
        total_trips += 1
    else:
        print("😕 Inga städer matchade dina kriterier perfekt.")
        print("Prova att vara mindre kräsen nästa gång!")
    
    # Fråga om användaren vill söka igen
    new_search = input("\n🔄 Vill du söka efter en annan destination? (ja/nej): ")
    
    # If-sats som avgör om vi fortsätter
    if new_search.lower() != "ja":
        running = False
        print(f"\n✈️ Tack för att du använde Semesterguiden!")
        print(f"Du har fått {total_trips} reserekommendationer. Lycklig resa! 🌴")
