import sqlite3

db = sqlite3.connect("../gra_baza.db")
cur = db.cursor()
cur.execute("CREATE TABLE IF NOT EXISTS rezultati (imya TEXT, peremoga TEXT, hp INT)")
db.commit()

imya = input("Yak tebe zvati: ")
hp = 100
mana = 30
shit = 0
mech = "stariy mech"
zillya = 0
moneti = 0
magiya = 0

print("Ti v temnomu pidzemelli Treba pobiti golovnogo bosa")

print("Kimnata 1")
print("Na stoli lejit zillya i miscok monet")
if input("1 - vzyaty zillya i moneti, 2 - piti dali: ") == "1":
    zillya = 1
    moneti = moneti + 10
    print("Ti vzyav zillya i 10 monet")
else:
    print("Pishov dali")

print("Kimnata 2")
print("Poperedu povze sliznyak")
if input("1 - vdariti mechem, 2 - tiho obiti: ") == "1":
    hp = hp - 10
    moneti = moneti + 15
    print("Peremig sliznyaka, vzyav 15 monet HP:", hp)
else:
    print("Ti proshov povz nogo")

print("Kimnata 3")
print("Kramnichka v pidzemelli Shit koshtuye 10 monet")
if moneti >= 10:
    if input("1 - kupiti shit, 2 - ne kupuvati: ") == "1":
        shit = 1
        moneti = moneti - 10
        print("Ti kupiv shit Moneti:", moneti)
    else:
        print("Ne kupiv shit")
else:
    print("Zamalo monet")

print("Kimnata 4")
print("Dva dzerkala: bliskuče i temne")
if input("1 - bliskuče, 2 - temne: ") == "2":
    mech = "charivniy mech"
    print("Znayshov charivniy mech Vin silniy")
else:
    print("Tut tilki tvoye vidobrazhennya")

print("Kimnata 5")
print("Stariy charyvnik proponuye navchiti magii vognu")
if input("1 - navchitisya magii, 2 - ne treba: ") == "1":
    magiya = 1
    mana = mana + 20
    print("Ti vchish magiyu vognu Mana:", mana)
else:
    print("Pishov dali bez magii")

print("Kimnata 6")
print("Skrynya za gratami")
if input("1 - vidkriti skrynyu, 2 - piti dali: ") == "1":
    mana = mana + 20
    moneti = moneti + 10
    print("Znayshov kristal mani i 10 monet Mana:", mana)
else:
    print("Pishov dali")

print("Kimnata 7")
print("Pastka z shipami na pidlozi")
if input("1 - perepribnuti, 2 - obереzhno idti: ") == "1":
    print("Ti legko perepribnuv pastku")
else:
    hp = hp - 10
    print("Ti zachipiv shipi HP:", hp)

print("Kimnata 8")
print("Velyki dveri pered bosom")
if input("1 - vipiti zillya (+30 HP), 2 - odrazu vidkriti dveri: ") == "1" and zillya > 0:
    hp = hp + 30
    zillya = 0
    print("Vipiv zillya HP:", hp)
else:
    print("Vidkriv dveri")

print("BOS 85 HP")
print("Visokiy bos z velikoyu sokiroyu")
bos_hp = 85

while bos_hp > 0 and hp > 0:
    print("Tvoi HP:", hp, "Mana:", mana, "Shit:", shit, "HP bosa:", bos_hp)
    if magiya == 1 and mana >= 15:
        diya = input("1 - vdariti, 2 - silniy udar (-10 HP), 3 - magiya vognu (-15 mani): ")
    else:
        diya = input("1 - vdariti, 2 - silniy udar (-10 HP): ")

    if diya == "3" and magiya == 1 and mana >= 15:
        mana = mana - 15
        bos_hp = bos_hp - 35
        print("Vognenniy udar HP bosa:", bos_hp, "Mana:", mana)
    elif diya == "2":
        hp = hp - 10
        if mech == "charivniy mech":
            bos_hp = bos_hp - 45
        else:
            bos_hp = bos_hp - 25
        print("Silniy udar HP bosa:", bos_hp, "Tvoi HP:", hp)
    else:
        if mech == "charivniy mech":
            bos_hp = bos_hp - 30
        else:
            bos_hp = bos_hp - 15
        print("Udar HP bosa:", bos_hp)

    if bos_hp > 0 and hp > 0:
        udar = 20
        if shit == 1:
            udar = 10
            print("Shit zahistiv tebe")
        hp = hp - udar
        print("Bos udariv u vidpovid Tvoi HP:", hp)

if hp > 0:
    print("URA TI PEREMOG BOSA")
    rez = "tak"
else:
    print("TI PROGRAV SPROBUY SHE RAZ")
    rez = "ni"

cur.execute("INSERT INTO rezultati VALUES (?, ?, ?)", (imya, rez, hp))
db.commit()

print("Tablitsya igriv:")
for ryad in cur.execute("SELECT * FROM rezultati"):
    print(ryad)

db.close()