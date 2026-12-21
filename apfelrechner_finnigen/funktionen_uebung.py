def apfelbedarf(elefanten, aepfel_pro_elefant):
    ergebnis = elefanten*aepfel_pro_elefant
    return ergebnis


def ganze_zahl(frage):
    while True:
        try:
            zahl =int(input(frage))
            if zahl < 0:
                print("Gib eine Zahl größer oder gleich null ein !")
            else:
                return zahl
        except ValueError:
            print("Finnigen braucht Zahlen zum Rechnen, keine Worte")


def dezimalzahl(frage):
    while True:
        try:
            zahl =float(input(frage))
            if zahl < 0:
                print("Gib eine Zahl größer oder gleich null ein !")
            else:
                return zahl
        except ValueError:
            print("Finnigen braucht Zahlen zum Rechnen, keine Worte")


elefanten = ganze_zahl("Wie viele Elefanten?")
aepfel_pro_elefant = ganze_zahl("Wie viele Äpfel braucht jeder Elefant?")
ergebnis =apfelbedarf(elefanten, aepfel_pro_elefant)
print("Die Elefanten brauchen", ergebnis,"Äpfel am Tag")
apfelpreis = dezimalzahl("Wie viel kostet ein Apfel ?")
print("Ein Apfel kostet", apfelpreis,"€")
