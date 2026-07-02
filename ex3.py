class Publication:
    def __init__(self, contenu, date=None):
        self.__contenu = contenu
        self.__date = date 

    def afficher(self):
        print(f"📌 Publication: {self.__contenu} (Date: {self.__date})")





class Utilisateur:
    def __init__(self, nom):
        self.__nom = nom
        self.__amis = []              # liste d'autres objets Utilisateur
        self.__publications = []     # liste d’objets Publication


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
    
    
class UtilisateurPremium(Utilisateur):
    def __init__(self, nom, maxAmis):
        super().__init__(nom)
        self.__maxAmis = maxAmis
        self.__amis = []

    def peutAjouterAmi(self):
        return len(self.__amis) < self.__maxAmis

    def ajouterAmiPremium(self, ami):
        if self.peutAjouterAmi() and ami.getNom() != self.getNom() and ami.getNom() not in self.__amis:
            self.__amis.append(ami.getNom())

    def ajouterPublication(self, publication):
        if not hasattr(self, '_UtilisateurPremium__publications'):
            self.__publications = []
        self.__publications.append(publication)

    def afficherInfos(self):
        print(f"⭐ Utilisateur Premium: {self.getNom()}")
        print(f"  🤝 Amis ({len(self.__amis)}/{self.__maxAmis}):", ", ".join(self.__amis) if self.__amis else "Aucun ami")
        if hasattr(self, '_UtilisateurPremium__publications') and self.__publications:
            print("  📄 Publications:")
            for pub in self.__publications:
                pub.afficher()
        else:
            print("  📭 Aucune publication")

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
up1.ajouterAmiPremium(u1)  # u1 est un utilisateur standard
up1.ajouterAmiPremium(u2)  # u2 est un utilisateur standard
pub1 = Publication("Bonjour tout le monde!", "2025-04-01")
up1.ajouterPublication(pub1)

up1.afficherInfos()
