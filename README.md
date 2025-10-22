# 🌍 Semesterguide

Ett program som hjälper dig hitta din perfekta semesterstad.

---

## Vad gör programmet?

Programmet ställer 6 frågor om vad du gillar (sol, strand, berg, ski, surf, kultur).  
Sen visar det vilka städer som passar dig bäst!

---

## Hur kör jag programmet?

```
python vacation_guide.py
```

Svara **ja** eller **nej** på frågorna.

---

## Filer

- `vacation_guide.py` - Programmet
- `cities.json` - 15 städer med egenskaper
- `README.md` - Den här filen

---

## Hur fungerar det?

### While-loopen

Håller programmet igång. Körs så länge `running = True`.  
När du säger nej till "spela igen" blir `running = False` och programmet stängs.

### For-loop 1 (Frågorna)

Går igenom alla 6 frågor, en i taget.  
Sparar dina svar (ja = True, nej = False).

### For-loop 2 (Städerna)

Går igenom alla 15 städer.  
För varje stad räknar programmet hur många procent den matchar dina önskemål.

### For-loop 3 (Räkna matchning)

Jämför varje egenskap hos staden med dina önskemål.  
Varje matchning = +1 poäng.

### If-satser

- **If 1:** Sparar ditt svar (ja eller nej)
- **If 2:** Kollar om staden matchar (+1 poäng om ja)
- **If 3:** Visar bara städer med minst 60% matchning
- **If 4:** Kollar om vi hittade några städer
- **If 5:** Kollar om du vill fortsätta

---

## Matchningsprocent - Exempel

**Du vill ha:** Sol, Strand, Surf, Kultur (inte Berg, inte Ski)

**Barcelona har:** Sol, Strand, Surf, Kultur (inte Berg, inte Ski)  
→ 6 av 6 matchar = **100%** ✅

**Tokyo har:** Kultur (inte Sol, inte Strand, inte Berg, inte Ski, inte Surf)  
→ 4 av 6 matchar = **66%** ✓

---

## Städer i programmet

Barcelona • Bali • Stockholm • Chamonix • Miami • Tokyo  
Rio de Janeiro • Whistler • Maldiverna • Paris • Dubai  
Phuket • Luleå • Sydney • Santorini

---

**Ha en bra resa!** ✈️
