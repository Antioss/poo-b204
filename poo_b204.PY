class Ordinateur:
    def __init__(self, nom, ram):
        self.nom = nom
        self.ram = ram
        self.en_panne = False
  
    def declarer_panne(self):
        self.en_panne = True

    def reparer(self):
        self.en_panne = False

    def est_puissant(self):
        if self.ram >= 16:
            return True
        else:
            return False

    def ajouter_ram(self, go):
        if go <= 0:
            return False
        else:
            self.ram += go
            return True

    def __str__(self):
        texte = self.nom + " qui a " +str(self.ram) + " GO"
        if self.en_panne == True:
            texte = texte + " est en panne"
        return texte
           


pc1 = Ordinateur("PC01", 8)
pc2 = Ordinateur("PC02", 16)
pc3 = Ordinateur("PC03", 4)

pc2.declarer_panne()

print(pc1.nom, pc1.ram)
print(pc2.nom, pc2.ram)
print(pc3.nom, pc3.ram)

pc3.ram = 8
print(pc3.nom, pc3.ram)

print(pc1.nom, pc1.en_panne)
print(pc2.nom, pc2.en_panne)
print(pc3.nom, pc3.en_panne)
print(pc1.nom, pc1.est_puissant())
print(pc2.nom, pc2.est_puissant())
print(pc3.nom, pc3.est_puissant())

parc = [pc1, pc2, pc3]
print(pc2)

def nb_en_panne(parc):
    compteur = 0
    for pc in parc:
        if pc.en_panne == True:
            compteur = compteur + 1
    return compteur

def plus_puissant(parc):
    meilleur_pc = parc[0]
    for pc in parc:
        if pc.ram > meilleur_pc.ram:
            meilleur_pc = pc
    return meilleur_pc

parc = [pc1, pc2, pc3]
print(nb_en_panne(parc))
print(plus_puissant(parc))