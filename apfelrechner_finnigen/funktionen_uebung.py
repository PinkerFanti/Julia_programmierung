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


def tageskosten(apfelbedarf, apfelpreis):
    ergebnis = apfelbedarf*apfelpreis
    return ergebnis

def wochenbedarf(aepfel_pro_woche):
    aepfel_pro_woche = (aepfel_pro_woche*7)
    return aepfel_pro_woche


elefanten = ganze_zahl("Wie viele Elefanten?")
aepfel_pro_elefant = ganze_zahl("Wie viele Äpfel braucht jeder Elefant?")
ergebnis =apfelbedarf(elefanten, aepfel_pro_elefant)
print("Die Elefanten brauchen", ergebnis,"Äpfel am Tag")
apfelpreis = dezimalzahl("Wie viel kostet ein Apfel ?")
kosten_tag = tageskosten(ergebnis, apfelpreis)
kosten_tag = round(kosten_tag, 2)
print("Die Äpfel kosten am Tag", kosten_tag,"€")
aepfel_pro_woche = wochenbedarf(ergebnis)
print("Wir brauchen", aepfel_pro_woche,"Äpfel pro Woche.")
kosten_woche = wochenbedarf(kosten_tag)
kosten_woche = round(kosten_woche, 2)
print("Die Äpfel kosten", kosten_woche,"€ in der Woche")