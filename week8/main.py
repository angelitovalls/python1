from persoon import Persoon
from auto import Auto


def main():
    persoon1 = Persoon("piet")
    print(persoon1.naam)

    auto1 = Auto("BMW")
    print(auto1.merk)

if __name__ == "__main__":
    main()
 #De gaurd zorgt ervoor dat de code alleen uitegevoerd word als het bestand direct start niet waneer het bestand als module in een andere geïmporteerd word