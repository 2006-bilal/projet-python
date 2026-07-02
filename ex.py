class Publication:
    def __init__(self, contenu, date=None):
        self.__contenu = contenu
        self.__date = date

    def afficher(self):
        print(f"📌 Publication: {self.__contenu} (Date: {self.__date})")


class Utilisateur:
    def __init__(self, nom):
        self.__nom = nom
        self.__amis = []
        self.__publications = []

    def __iadd__(self, ami):
        if isinstance(ami, Utilisateur):
            if ami.getNom() != self.__nom and ami not in self.__amis:
                self.__amis.append(ami)
        return self

    def ajouterPublication(self, publication):
        self.__publications.append(publication)

    def afficherInfos(self):
        print(f"👤 Utilisateur: {self.__nom}")
        if self.__amis:
            print("  🤝 Amis:", ", ".join([ami.getNom() for ami in self.__amis]))
        else:
            print("  🤝 Amis: Aucun ami")

        if self.__publications:
            print("  📄 Publications:")
            for pub in self.__publications:
                pub.afficher()
        else:
            print("  📭 Aucune publication")

    def getNom(self):
        return self.__nom

    def getAmis(self):
        return self.__amis

    def getPublications(self):
        return self.__publications


class UtilisateurPremium(Utilisateur):
    def __init__(self, nom, maxAmis):
        super().__init__(nom)
        self.__maxAmis = maxAmis

    def peutAjouterAmi(self):
        return len(self.getAmis()) < self.__maxAmis

    def ajouterAmiPremium(self, ami):
        if isinstance(ami, Utilisateur) and self.peutAjouterAmi():
            if ami.getNom() != self.getNom() and ami not in self.getAmis():
                self.getAmis().append(ami)

    def afficherInfos(self):
        amis = self.getAmis()
        publications = self.getPublications()
        print(f"⭐ Utilisateur Premium: {self.getNom()}")
        print(f"  🤝 Amis ({len(amis)}/{self.__maxAmis}):", ", ".join([ami.getNom() for ami in amis]) if amis else "Aucun ami")
        if publications:
            print("  📄 Publications:")
            for pub in publications:
                pub.afficher()
        else:
            print("  📭 Aucune publication")


# === Code de test principal ===
if __name__ == "__main__":
    pub1 = Publication("Salut tout le monde!", "2025-04-01")
    pub2 = Publication("Je suis content aujourd'hui.", "2025-04-02")

    u1 = Utilisateur("Ali")
    u2 = Utilisateur("Sara")

    u1 += u2
    u1.ajouterPublication(pub1)
    u2.ajouterPublication(pub2)

    u1.afficherInfos()
    print()
    u2.afficherInfos()


    up1 = UtilisateurPremium("Diana", 2)
    up1.ajouterAmiPremium(u1)
    up1.ajouterAmiPremium(u2)
    pub3 = Publication("Bonjour tout le monde!", "2025-04-03")
    up1.ajouterPublication(pub3)

    print()
    up1.afficherInfos()