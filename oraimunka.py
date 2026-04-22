class Karakter:
    def __init__(self,nev:str,rend:str,lezerkard:str,midiklorian:int):
        self.Nev = nev
        self.Rend = rend
        self.Lezerkard = lezerkard
        self.Midiklorian = midiklorian
    def __str__(self):
        return f"{self.Nev:20}| {self.Rend:6}| {self.Lezerkard:6}| {self.Midiklorian}"
def atlagosMidiklorian():
    osszeg=0 
    for karakter in karakterek:
        osszeg += karakter.Midiklorian
    return osszeg/len(karakterek)
def atalagfeletiMid():
    for karakter in karakterek:
        if karakter.Midiklorian>atlagosMidiklorian():
            print(karakter)

#adatok beolvasása fájlból és mentése objektumlistába
karakterek = []
with open("star-wars.csv","r",encoding = "utf-8") as fajl:
    fajl.readline()
    for sor in fajl:
        darabol = sor.split(',')
        peldany = Karakter(darabol[0],darabol[1],darabol[2],int(darabol[3]))
        karakterek.append(peldany)

#Listázd ki a Jediket. Hány Jedi van összesen?
jediDb = 0
piroskard=0
for karakter in karakterek:
    if karakter.Rend == "Jedi":
        print(karakter)
        jediDb+=1
print(f"Jedik száma: {jediDb}")

maxMidiklorian=0
leggerosebbsith=""
for karakter in karakterek:
    if karakter.Rend == "Sith" and karakter.Midiklorian>maxMidiklorian:
        maxMidiklorian= karakter.Midiklorian
        leggerosebbsith= karakter.Nev
print(f'A leggerosebb Sith: {leggerosebbsith}, midiklorian szám: {maxMidiklorian}')

for karakter in karakterek:
    if karakter.Rend == 'Jedi' and karakter.Lezerkard =='piros':
        print(karakter)

minMidiklorian=20000
leggyengebbJedi=""
for karakter in karakterek:
    if karakter.Rend=="Jedi" and karakter.Midiklorian<minMidiklorian:
        minMidiklorian = karakter.Midiklorian
        leggyengebbJedi= karakter.Nev
print(f'A leggyengebb Jedi: {leggyengebbJedi}, midiklorian szam: {minMidiklorian}')

for karakter in karakterek:
    if karakter.Nev == "Ahsoka Tano":
        print(f'Ahsoka Tano kardja: {karakter.Lezerkard}')
atalagfeletiMid()