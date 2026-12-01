from random import choice
from assets import * # import ASCII podob kamene, papíru a nůžek
# print(nuzky, papir, kamen)

MOZNOSTI = ["kamen", "nuzky", "papir"]
print("Možnosti:\n1. Kámen\n2. Nůžky\n3. Papír")
try:
    vyber_hrace: int = int(input("Vyberte si jednu z možností: "))
except ValueError:
    print("Musíte zadat celé číslo z výběru [1, 2, 3]")
    exit()

tip_pc: str = choice(MOZNOSTI)
tip_hrac: str # po vyhodnocení podmínky se přiřadí správná hodnota

if vyber_hrace == 1:
    tip_hrac = MOZNOSTI[0]
elif vyber_hrace == 2:
    tip_hrac = MOZNOSTI[1]
elif vyber_hrace == 3:
    tip_hrac = MOZNOSTI[2]
else:
    print("Váš výběr není platný! Hra ukončena.")
    exit()

if tip_hrac == tip_pc:
    print("Remíza")
    tip_hrac = eval(tip_hrac)
    tip_pc = eval(tip_pc)
    print(f"PC: {tip_pc}\nHRAC: {tip_hrac}")
elif (tip_hrac == MOZNOSTI[0] and tip_pc == MOZNOSTI[1]) or (tip_hrac == MOZNOSTI[1] and tip_pc == MOZNOSTI[2]) or (tip_hrac == MOZNOSTI[2] and tip_pc == MOZNOSTI[0]):
    print("Výhra")
    tip_hrac = eval(tip_hrac)
    tip_pc = eval(tip_pc)
    print(f"PC: {tip_pc}\nHRAC: {tip_hrac}")
else:
    print("Prohra")
    tip_hrac = eval(tip_hrac)
    tip_pc = eval(tip_pc)
    print(f"PC: {tip_pc}\nHRAC: {tip_hrac}")