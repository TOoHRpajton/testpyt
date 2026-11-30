# Vizitka
jmeno = input("Zadejte jméno: ").strip().upper()
prijmeni = input("Zadejte příjmení: ").strip().upper()
trida = input("Zadejte třídu: ").strip().upper()

cele_jmeno_velke = f"{jmeno} {prijmeni}".upper()
login = f"{prijmeni.lower()}.{jmeno.lower()}"
email = f"{login}@nejakaskola.com"

print(email)

cara = "=" * 40
print("\n" + cara)
print(f"Jméno a příjmení: {cele_jmeno_velke}")
print(f"Třída: {trida}")
print(cara)