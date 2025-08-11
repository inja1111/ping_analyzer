import subprocess
import re
import matplotlib.pyplot as plt


def pingaj(adresa, broj_pingova=5):
    print(f"Pingam adresu: {adresa}, {broj_pingova} puta...")

    latencije = []

    for i in range(broj_pingova):
        rezultat = subprocess.run(
            ["ping", "-n", "1", adresa], capture_output=True, text=True
        )

        # Traži redak koji sadrži "Average" ili "Vrijeme"
        izlaz = rezultat.stdout
        match = re.search(r"Average = (\d+)ms", izlaz) or re.search(
            r"Vrijeme=(\d+)ms", izlaz
        )

        if match:
            latencija = int(match.group(1))
            latencije.append(latencija)
            print(f"{i+1}. Ping: {latencija} ms")
        else:
            print(f"{i+1}. Ping nije uspio.")
            latencije.append(None)

    return latencije


def analiziraj(latencije):
    uspjesni_pingovi = [l for l in latencije if l is not None]

    if not uspjesni_pingovi:
        print("Nema dostupnih pingova za analizu.")
        return

    prosjek = sum(uspjesni_pingovi) / len(uspjesni_pingovi)
    min_vrijeme = min(uspjesni_pingovi)
    max_vrijeme = max(uspjesni_pingovi)

    print(f"\n📊 Statistika:")
    print(f"- Prosječna latencija: {prosjek:.2f} ms")
    print(f"- Najmanja latencija: {min_vrijeme} ms")
    print(f"- Najveća latencija: {max_vrijeme} ms")
    print(f"- Izgubljeni paketi: {latencije.count(None)}")

    # Crtaj graf
    plt.plot([i + 1 for i in range(len(latencije))], latencije, marker="o")
    plt.title(f"Latencija za {len(latencije)} pingova")
    plt.xlabel("Ping broj")
    plt.ylabel("Vrijeme (ms)")
    plt.grid(True)
    plt.show()


# Glavna logika
if __name__ == "__main__":
    adresa = input("Unesi IP adresu ili domenu koju želiš pingati: ")
    broj_pingova = input("Koliko puta želiš pingati? (default = 5): ")

    try:
        broj_pingova = int(broj_pingova)
    except:
        broj_pingova = 5

    latencije = pingaj(adresa, broj_pingova)
    analiziraj(latencije)
