class Ordinateur:
    def __init__(self, nom, ram):
        self.nom = nom
        self.ram = ram
        self.en_panne = False

pc1 = Ordinateur("PC01", 8)
pc2 = Ordinateur("PC02", 16)
pc3 = Ordinateur("PC03", 4)

print(pc1.nom, pc1.ram)
print(pc2.nom, pc2.ram)
print(pc3.nom, pc3.ram)

pc3.ram = 8
print(pc3.nom, pc3.ram)
