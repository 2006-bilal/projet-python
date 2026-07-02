class Publication:
    def __init__(self, contenu, date):
        self.__contenu = contenu
        self.__date = date
    def afficher(self):
        print(f"Publication: {self.__contenu} (Date: {self.__date})")

class Utilisateur:
    def __init__(self, nom):
        self.__nom = nom
        self.__amis = []
        self.__publications = []

    def __iadd__(self, ami):
        if ami.getNom() != self.__nom and ami.getNom() not in self.__amis:
            self.__amis.append(ami.getNom())
        return self

    def ajouterPublication(self, publication):
        self.__publications.append(publication)

    def afficherInfos(self):
        print(f"👤 Utilisateur: {self.__nom}")
        print("  🤝 Amis:", ", ".join(self.__amis) if self.__amis else "Aucun ami")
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

class ReseauSocial:
    def __init__(self):
        self.__utilisateursStandards = []
        self.__utilisateursPremium = []

    def ajouterUtilisateurStandard(self, utilisateur):
        self.__utilisateursStandards.append(utilisateur)

    def ajouterUtilisateurPremium(self, utilisateur):
        self.__utilisateursPremium.append(utilisateur)

    def afficherUtilisateurs(self):
        print("===== UTILISATEURS STANDARDS =====")
        for u in self.__utilisateursStandards:
            u.afficherInfos()
            print("----------------------------")
        print("===== UTILISATEURS PREMIUM =====")
        for up in self.__utilisateursPremium:
            up.afficherInfos()
            print("----------------------------")


if __name__ == "__main__":

    pub1 = Publication("Bonjour tout le monde!", "2025-04-01")
    pub2 = Publication("J'adore Python 🐍", "2025-04-02")
    pub3 = Publication("Vacances bientôt !", "2025-04-03")


    u1 = Utilisateur("bilal")
    u2 = Utilisateur("walid")
    u3 = Utilisateur("wiam")

    u1 += u2
    u2 += u3
    u1.ajouterPublication(pub1)
    u2.ajouterPublication(pub2)

    
    up1 = UtilisateurPremium("reda", 2)
    up2 = UtilisateurPremium("ali", 1)

    up1.ajouterAmiPremium(u1)
    up1.ajouterAmiPremium(u3) 
    up1.ajouterAmiPremium(u2)

    up1.ajouterPublication(pub3)
    up2.ajouterPublication(pub2)

  
    reseau = ReseauSocial()
    reseau.ajouterUtilisateurStandard(u1)
    reseau.ajouterUtilisateurStandard(u2)
    reseau.ajouterUtilisateurPremium(up1)
    reseau.ajouterUtilisateurPremium(up2)

    
    reseau.afficherUtilisateurs()
