elefanten =int(input("Wieviele Elefanten hat der Rüselzoo-Safari ?"))
while elefanten < 0:
    print("Die Zahl der Elefanten darf nicht negativ sein.")
    elefanten =int(input("Wieviele Elefanten hat der Rüselzoo-Safari ?"))
aepfel_pro_elefant =int(input("Wieviele Äpfel bekommt jeder Elefant ?"))
while aepfel_pro_elefant < 0:
    print("Die Elefanten produzieren keine Äpfel, die Zahl muss positiv sein")
    aepfel_pro_elefant =int(input("Wieviele Äpfel bekommt jeder Elefant ?"))
apfelpreis =float((input)("Wie viel kostet ein Apfel ?"))
while apfelpreis <0:
    print("Der Preis der Äpfel darf nicht negativ sein")
    apfelpreis =float((input)("Wie viel kostet ein Apfel ?"))
budget=float((input)("Wie viel Geld hat Finnigen in seinem Geldbeutel ?"))
while budget <0:
    print("Finnigen muss erstmal seine Schulden bezahlen, mit negativem Geld bekommt er keine Äpfel.")
    budget=float((input)("Wie viel Geld hat Finnigen in seinem Geldbeutel ?"))
gesamt = elefanten*aepfel_pro_elefant
apfelpreis_tag = gesamt*apfelpreis
print("In der Rüsselzoo-Safari brauchen wir am Tag",gesamt , "Äpfel. Diese kosten",apfelpreis_tag , "€ am Tag.")
wocheneinkauf = gesamt*7
apfelpreis_woche = apfelpreis_tag*7
print("Für einen Wocheneinkauf muss Finnigen",wocheneinkauf ,"Äpfel einkaufen. Das kostet",apfelpreis_woche ,"€ in der Woche")
rabatt = apfelpreis_woche*0.15
rabatt =round(rabatt, 2)
print("Finnigen bekommt",rabatt ,"€ Rabatt, weil er niedlich winkt.")
endpreis = apfelpreis_woche-rabatt
endpreis= round(endpreis, 2)
print("Finnigen zahlt deshalb mit seinem Wink-Rabatt",endpreis ,"€ in der Woche für den Apfelvorrat.")
restbetrag= endpreis-budget
restbetrag= round(restbetrag, 2)
restgeld= budget-endpreis
restgeld= round(restgeld, 2)
if budget < endpreis:
    print("Finnigens Geld reicht leider nicht für alle Elefanten. Oh nein ist jetzt Diät angesagt oder gibt dir Pinki die fehlenden",restbetrag ,"€ um die Krise abzuwenden ?")
else:
    print("Juchu Finnigens Geld reicht für alle Äpfel, keine Diät nötig. Dein Restgeld beträgt",restgeld ,"€")