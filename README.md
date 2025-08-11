# Ping Analyzer – Mjerenje Latencije (Python)

Jednostavna Python aplikacija koja koristi naredbu `ping` za mjerenje latencije do određene adrese (npr. google.com).

## Što aplikacija radi:

- Pita korisnika za IP adresu ili domenu
- Pita koliko puta želi pingati (npr. 5 puta)
- Ispisuje latenciju svakog pinga
- Računa prosjek, minimum i maksimum
- Prikazuje latencije kao graf

## Korištene tehnologije:

- Python 3
- subprocess
- re (Regular expressions)
- matplotlib (za crtanje grafa)

## Pokretanje:

```bash
python mjerenje.py