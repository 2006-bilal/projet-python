class Publication:
    def __init__(self, contenu, date=None):
        self.__contenu = contenu
        self.__date = date 

    def afficher(self):
        print(f"📌 Publication: {self.__contenu} (Date: {self.__date})")


# Exemple d'utilisation :
if __name__ == "__main__":
    pub = Publication("première publication " , "2025-04-01")
    pub.afficher()


# from datetime import datetime

# class Publication:
#     def __init__(self, contenu, date=None):
#         self.__contenu = contenu
#         self.__date = date if date else datetime.now().strftime("%Y-%m-%d %H:%M:%S")

#     def afficher(self):
#         print(f"Publication: {self.__contenu} (Date: {self.__date})")

# # Exemple d'utilisation :
# if __name__ == "__main__":
#     pub = Publication("Ceci est ma première publication !")
#     pub.afficher()