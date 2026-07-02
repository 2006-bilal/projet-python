# Classe représentant une publication dans le réseau social
class Publication:
    def __init__(self, contenu, date):
        self.__contenu = contenu  # Contenu de la publication
        self.__date = date        # Date de la publication

    def afficher(self):
        print(f"Publication: {self.__contenu} (Date: {self.__date})")

# Classe représentant un utilisateur standard
class Utilisateur:
    def __init__(self, nom):
        self.__nom = nom              # Nom de l'utilisateur
        self.__amis = []              # Liste des noms des amis
        self.__publications = []      # Liste des publications

    # Surcharge de l'opérateur += pour ajouter un ami
    def __iadd__(self, ami):
        if ami.getNom() != self.__nom and ami.getNom() not in self.__amis:
            self.__amis.append(ami.getNom())
        return self

    # Ajouter une publication à la liste
    def ajouterPublication(self, publication):
        self.__publications.append(publication)

    # Afficher les informations de l'utilisateur
    def afficherInfos(self):
        print(f"👤 Utilisateur: {self.__nom}")
        print("  🤝 Amis:", ", ".join(self.__amis) if self.__amis else "Aucun ami")
        if self.__publications:
            print("  📄 Publications:")
            for pub in self.__publications:
                pub.afficher()
        else:
            print("  📭 Aucune publication")

    # Récupérer le nom de l'utilisateur
    def getNom(self):
        return self.__nom

# Classe représentant un utilisateur premium, dérivée de Utilisateur
class UtilisateurPremium(Utilisateur):
    def __init__(self, nom, maxAmis):
        super().__init__(nom)        # Appel au constructeur de la classe parente
        self.__maxAmis = maxAmis     # Nombre maximum d'amis permis
        self.__amis = []             # Redéfinition de la liste des amis

    # Vérifie si l'utilisateur peut ajouter un nouvel ami
    def peutAjouterAmi(self):
        return len(self.__amis) < self.__maxAmis

    # Ajouter un ami si la limite n’est pas atteinte
    def ajouterAmiPremium(self, ami):
        if self.peutAjouterAmi() and ami.getNom() != self.getNom() and ami.getNom() not in self.__amis:
            self.__amis.append(ami.getNom())

    # Ajouter une publication à l'utilisateur premium
    def ajouterPublication(self, publication):
        if not hasattr(self, '_UtilisateurPremium__publications'):
            self.__publications = []
        self.__publications.append(publication)

    # Afficher les infos d’un utilisateur premium
    def afficherInfos(self):
        print(f"⭐ Utilisateur Premium: {self.getNom()}")
        print(f"  🤝 Amis ({len(self.__amis)}/{self.__maxAmis}):", ", ".join(self.__amis) if self.__amis else "Aucun ami")
        if hasattr(self, '_UtilisateurPremium__publications') and self.__publications:
            print("  📄 Publications:")
            for pub in self.__publications:
                pub.afficher()
        else:
            print("  📭 Aucune publication")

# Classe représentant le réseau social contenant les utilisateurs
class ReseauSocial:
    def __init__(self):
        self.__utilisateursStandards = []  # Liste des utilisateurs standards
        self.__utilisateursPremium = []    # Liste des utilisateurs premium

    # Ajouter un utilisateur standard au réseau
    def ajouterUtilisateurStandard(self, utilisateur):
        self.__utilisateursStandards.append(utilisateur)

    # Ajouter un utilisateur premium au réseau
    def ajouterUtilisateurPremium(self, utilisateur):
        self.__utilisateursPremium.append(utilisateur)

    # Afficher tous les utilisateurs (standards et premium)
    def afficherUtilisateurs(self):
        print("===== UTILISATEURS STANDARDS =====")
        for u in self.__utilisateursStandards:
            u.afficherInfos()
            print("----------------------------")
        print("===== UTILISATEURS PREMIUM =====")
        for up in self.__utilisateursPremium:
            up.afficherInfos()
            print("----------------------------")

# Exemple d'utilisation
if __name__ == "__main__":
    # Création des publications
    pub1 = Publication("Bonjour tout le monde!", "2025-04-01")
    pub2 = Publication("J'adore Python 🐍", "2025-04-02")
    pub3 = Publication("Vacances bientôt !", "2025-04-03")

    # Utilisateurs standards
    u1 = Utilisateur("bilal")
    u2 = Utilisateur("Bob")
    u3 = Utilisateur("Charlie")

    u1 += u2  # bilal ajoute Bob comme ami
    u2 += u3  # Bob ajoute Charlie comme ami
    u1.ajouterPublication(pub1)
    u2.ajouterPublication(pub2)

    # Utilisateurs premium
    up1 = UtilisateurPremium("Diana", 2)
    up2 = UtilisateurPremium("Eli", 1)

    up1.ajouterAmiPremium(u1)   # Diana ajoute bilal
    up1.ajouterAmiPremium(u3)   # Diana ajoute Charlie
    up1.ajouterAmiPremium(u2)   # Ne fonctionne pas : dépasse la limite

    up1.ajouterPublication(pub3)
    up2.ajouterPublication(pub2)

    # Création du réseau social
    reseau = ReseauSocial()
    reseau.ajouterUtilisateurStandard(u1)
    reseau.ajouterUtilisateurStandard(u2)
    reseau.ajouterUtilisateurPremium(up1)
    reseau.ajouterUtilisateurPremium(up2)

    # Affichage de tous les utilisateurs
    reseau.afficherUtilisateurs()
