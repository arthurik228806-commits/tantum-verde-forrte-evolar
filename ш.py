import random
#dengi
m = 500
#energia
e = 250
#intelekt
i = 30
#zadania
z = 10
a = 0
def work():
    global m
    global e
    global i
    global z
    global a
    print("Working...")
    m = m + 200
    e = e - 120
    i = i + 1
    z = z - 1
    print("grohi",m)
    print("energia",e)
    print("intelekt",i)
    print("zadania",z)

def chill():
    global m
    global e
    global i
    global z
    print("Chilling...")
    e = e + 150
    m = m - 100
    z = z + 1
    i = i - 1

for i in range(365):


    a = random.randint(1,2)
    if a == 1:
        work()
    elif a == 2:
        chill()
    print("grohi", m)
    print("energia", e)
    print("intelekt", i)
    print("zadania", z)
    if z <= 0:
        print("zavdania zancilisa")
    if z >= 30:
        print("zadania duzebagato")
    if m <= 0:
        print("groshi zakinchilisa")
    if e <= 0:
        print("energii nema")
    if i <= 0:
        print("otupiv")