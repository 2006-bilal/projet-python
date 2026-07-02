import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime


class Publication:
    def __init__(self, contenu, date):
        self.__contenu = contenu
        self.__date = date

    def afficher(self):
        return f"Publication: {self.__contenu} (Date: {self.__date})"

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
        infos = f"👤 Utilisateur: {self.__nom}\n"
        infos += "  🤝 Amis: " + (", ".join(self.__amis) if self.__amis else "Aucun ami")
        if self.__publications:
            infos += "\n  📄 Publications:\n"
            for pub in self.__publications:
                infos += "    - " + pub.afficher() + "\n"
        else:
            infos += "\n  📭 Aucune publication"
        return infos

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
        self.__amis = []

    def peutAjouterAmi(self):
        return len(self.__amis) < self.__maxAmis

    def ajouterAmiPremium(self, ami):
        if self.peutAjouterAmi() and ami.getNom() != self.getNom() and ami.getNom() not in self.__amis:
            self.__amis.append(ami.getNom())
            return True
        return False

    def afficherInfos(self):
        infos = f"⭐ Utilisateur Premium: {self.getNom()}\n"
        infos += f"  🤝 Amis ({len(self.__amis)}/{self.__maxAmis}): " + (", ".join(self.__amis) if self.__amis else "Aucun ami")
        if self.getPublications():
            infos += "\n  📄 Publications:\n"
            for pub in self.getPublications():
                infos += "    - " + pub.afficher() + "\n"
        else:
            infos += "\n  📭 Aucune publication"
        return infos

class ReseauSocial:
    def __init__(self):
        self.__utilisateursStandards = []
        self.__utilisateursPremium = []

    def ajouterUtilisateurStandard(self, utilisateur):
        self.__utilisateursStandards.append(utilisateur)

    def ajouterUtilisateurPremium(self, utilisateur):
        self.__utilisateursPremium.append(utilisateur)

    def getUtilisateurs(self):
        return self.__utilisateursStandards + self.__utilisateursPremium

    def afficherUtilisateurs(self):
        result = "===== UTILISATEURS STANDARDS =====\n"
        for u in self.__utilisateursStandards:
            result += u.afficherInfos() + "\n----------------------------\n"
        result += "\n===== UTILISATEURS PREMIUM =====\n"
        for up in self.__utilisateursPremium:
            result += up.afficherInfos() + "\n----------------------------\n"
        return result


class ReseauSocialApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Réseau Social")
        self.root.geometry("900x700")
        self.root.lift()
        self.root.attributes('-topmost', True)
        self.root.after(100, lambda: self.root.attributes('-topmost', False))

        self.reseau = ReseauSocial()
        self.create_widgets()

    def create_widgets(self):
        self.notebook = ttk.Notebook(self.root)
        self.notebook.pack(expand=True, fill='both')

        self.user_tab = ttk.Frame(self.notebook)
        self.friends_tab = ttk.Frame(self.notebook)
        self.posts_tab = ttk.Frame(self.notebook)
        self.display_tab = ttk.Frame(self.notebook)

        self.notebook.add(self.user_tab, text="Utilisateurs")
        self.notebook.add(self.friends_tab, text="Amis")
        self.notebook.add(self.posts_tab, text="Publications")
        self.notebook.add(self.display_tab, text="Résumé")

        self.setup_user_tab()
        self.setup_friends_tab()
        self.setup_posts_tab()
        self.setup_display_tab()

    def setup_user_tab(self):
        frame = ttk.LabelFrame(self.user_tab, text="Créer un utilisateur")
        frame.pack(padx=10, pady=10, fill='x')

        ttk.Label(frame, text="Nom:").grid(row=0, column=0, padx=5, pady=5)
        self.name_entry = ttk.Entry(frame)
        self.name_entry.grid(row=0, column=1, padx=5, pady=5)

        ttk.Label(frame, text="Type:").grid(row=1, column=0, padx=5, pady=5)
        self.user_type = tk.StringVar(value="standard")
        ttk.Radiobutton(frame, text="Standard", variable=self.user_type, value="standard").grid(row=1, column=1)
        ttk.Radiobutton(frame, text="Premium", variable=self.user_type, value="premium").grid(row=1, column=2)

        ttk.Label(frame, text="Max amis:").grid(row=2, column=0, padx=5, pady=5)
        self.max_spin = ttk.Spinbox(frame, from_=1, to=100, state="disabled")
        self.max_spin.grid(row=2, column=1)

        ttk.Button(frame, text="Créer", command=self.create_user).grid(row=3, column=0, columnspan=3, pady=10)

        self.user_listbox = tk.Listbox(self.user_tab)
        self.user_listbox.pack(expand=True, fill='both', padx=10, pady=10)

        self.user_type.trace_add("write", lambda *args: self.max_spin.config(state="normal" if self.user_type.get() == "premium" else "disabled"))

    def setup_friends_tab(self):
        ttk.Label(self.friends_tab, text="Utilisateur:").pack()
        self.user_combobox = ttk.Combobox(self.friends_tab, state='readonly')
        self.user_combobox.pack()

        self.friends_listbox = tk.Listbox(self.friends_tab)
        self.friends_listbox.pack(fill='both', expand=True, padx=10, pady=10)

        ttk.Label(self.friends_tab, text="Ajouter un ami:").pack()
        self.friend_combobox = ttk.Combobox(self.friends_tab, state='readonly')
        self.friend_combobox.pack()

        ttk.Button(self.friends_tab, text="Ajouter ami", command=self.add_friend).pack(pady=10)

    def setup_posts_tab(self):
        ttk.Label(self.posts_tab, text="Utilisateur:").pack()
        self.post_user_combobox = ttk.Combobox(self.posts_tab, state='readonly')
        self.post_user_combobox.pack()

        ttk.Label(self.posts_tab, text="Contenu:").pack()
        self.post_content = tk.Text(self.posts_tab, height=4)
        self.post_content.pack()

        ttk.Label(self.posts_tab, text="Date (YYYY-MM-DD):").pack()
        self.post_date = ttk.Entry(self.posts_tab)
        self.post_date.insert(0, datetime.now().strftime("%Y-%m-%d"))
        self.post_date.pack()

        ttk.Button(self.posts_tab, text="Publier", command=self.add_post).pack(pady=5)

        self.posts_listbox = tk.Listbox(self.posts_tab)
        self.posts_listbox.pack(expand=True, fill='both', padx=10, pady=10)

    def setup_display_tab(self):
        self.display_text = tk.Text(self.display_tab, wrap="word")
        self.display_text.pack(expand=True, fill='both', padx=10, pady=10)
        ttk.Button(self.display_tab, text="Afficher réseau", command=self.display_network).pack(pady=10)

    def create_user(self):
        nom = self.name_entry.get().strip()
        if not nom:
            messagebox.showerror("Erreur", "Nom requis")
            return

        if self.user_type.get() == "standard":
            user = Utilisateur(nom)
            self.reseau.ajouterUtilisateurStandard(user)
        else:
            try:
                max_amis = int(self.max_spin.get())
                user = UtilisateurPremium(nom, max_amis)
                self.reseau.ajouterUtilisateurPremium(user)
            except ValueError:
                messagebox.showerror("Erreur", "Nombre max invalide")
                return

        self.name_entry.delete(0, 'end')
        self.update_all()
        messagebox.showinfo("Succès", f"Utilisateur '{nom}' créé.")

    def update_all(self):
        users = [u.getNom() for u in self.reseau.getUtilisateurs()]
        self.user_combobox['values'] = users
        self.friend_combobox['values'] = users
        self.post_user_combobox['values'] = users
        self.user_listbox.delete(0, 'end')
        for u in self.reseau.getUtilisateurs():
            prefix = "⭐ " if isinstance(u, UtilisateurPremium) else "👤 "
            self.user_listbox.insert('end', prefix + u.getNom())

    def add_friend(self):
        u_nom = self.user_combobox.get()
        f_nom = self.friend_combobox.get()
        u = next((x for x in self.reseau.getUtilisateurs() if x.getNom() == u_nom), None)
        f = next((x for x in self.reseau.getUtilisateurs() if x.getNom() == f_nom), None)

        if u and f:
            if isinstance(u, UtilisateurPremium):
                if not u.peutAjouterAmi():
                    messagebox.showerror("Erreur", "Limite d'amis atteinte.")
                    return
                if u.ajouterAmiPremium(f):
                    messagebox.showinfo("Succès", "Ami ajouté.")
            else:
                u += f
                messagebox.showinfo("Succès", "Ami ajouté.")
        self.update_all()
import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime


class Publication:
    def __init__(self, contenu, date):
        self.__contenu = contenu
        self.__date = date

    def afficher(self):
        return f"Publication: {self.__contenu} (Date: {self.__date})"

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
        infos = f"👤 Utilisateur: {self.__nom}\n"
        infos += "  🤝 Amis: " + (", ".join(self.__amis) if self.__amis else "Aucun ami")
        if self.__publications:
            infos += "\n  📄 Publications:\n"
            for pub in self.__publications:
                infos += "    - " + pub.afficher() + "\n"
        else:
            infos += "\n  📭 Aucune publication"
        return infos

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
        self.__amis = []

    def peutAjouterAmi(self):
        return len(self.__amis) < self.__maxAmis

    def ajouterAmiPremium(self, ami):
        if self.peutAjouterAmi() and ami.getNom() != self.getNom() and ami.getNom() not in self.__amis:
            self.__amis.append(ami.getNom())
            return True
        return False

    def afficherInfos(self):
        infos = f"⭐ Utilisateur Premium: {self.getNom()}\n"
        infos += f"  🤝 Amis ({len(self.__amis)}/{self.__maxAmis}): " + (", ".join(self.__amis) if self.__amis else "Aucun ami")
        if self.getPublications():
            infos += "\n  📄 Publications:\n"
            for pub in self.getPublications():
                infos += "    - " + pub.afficher() + "\n"
        else:
            infos += "\n  📭 Aucune publication"
        return infos

class ReseauSocial:
    def __init__(self):
        self.__utilisateursStandards = []
        self.__utilisateursPremium = []

    def ajouterUtilisateurStandard(self, utilisateur):
        self.__utilisateursStandards.append(utilisateur)

    def ajouterUtilisateurPremium(self, utilisateur):
        self.__utilisateursPremium.append(utilisateur)

    def getUtilisateurs(self):
        return self.__utilisateursStandards + self.__utilisateursPremium

    def afficherUtilisateurs(self):
        result = "===== UTILISATEURS STANDARDS =====\n"
        for u in self.__utilisateursStandards:
            result += u.afficherInfos() + "\n----------------------------\n"
        result += "\n===== UTILISATEURS PREMIUM =====\n"
        for up in self.__utilisateursPremium:
            result += up.afficherInfos() + "\n----------------------------\n"
        return result


class ReseauSocialApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Réseau Social")
        self.root.geometry("900x700")
        self.root.lift()
        self.root.attributes('-topmost', True)
        self.root.after(100, lambda: self.root.attributes('-topmost', False))

        self.reseau = ReseauSocial()
        self.create_widgets()

    def create_widgets(self):
        self.notebook = ttk.Notebook(self.root)
        self.notebook.pack(expand=True, fill='both')

        self.user_tab = ttk.Frame(self.notebook)
        self.friends_tab = ttk.Frame(self.notebook)
        self.posts_tab = ttk.Frame(self.notebook)
        self.display_tab = ttk.Frame(self.notebook)

        self.notebook.add(self.user_tab, text="Utilisateurs")
        self.notebook.add(self.friends_tab, text="Amis")
        self.notebook.add(self.posts_tab, text="Publications")
        self.notebook.add(self.display_tab, text="Résumé")

        self.setup_user_tab()
        self.setup_friends_tab()
        self.setup_posts_tab()
        self.setup_display_tab()

    def setup_user_tab(self):
        frame = ttk.LabelFrame(self.user_tab, text="Créer un utilisateur")
        frame.pack(padx=10, pady=10, fill='x')

        ttk.Label(frame, text="Nom:").grid(row=0, column=0, padx=5, pady=5)
        self.name_entry = ttk.Entry(frame)
        self.name_entry.grid(row=0, column=1, padx=5, pady=5)

        ttk.Label(frame, text="Type:").grid(row=1, column=0, padx=5, pady=5)
        self.user_type = tk.StringVar(value="standard")
        ttk.Radiobutton(frame, text="Standard", variable=self.user_type, value="standard").grid(row=1, column=1)
        ttk.Radiobutton(frame, text="Premium", variable=self.user_type, value="premium").grid(row=1, column=2)

        ttk.Label(frame, text="Max amis:").grid(row=2, column=0, padx=5, pady=5)
        self.max_spin = ttk.Spinbox(frame, from_=1, to=100, state="disabled")
        self.max_spin.grid(row=2, column=1)

        ttk.Button(frame, text="Créer", command=self.create_user).grid(row=3, column=0, columnspan=3, pady=10)

        self.user_listbox = tk.Listbox(self.user_tab)
        self.user_listbox.pack(expand=True, fill='both', padx=10, pady=10)

        self.user_type.trace_add("write", lambda *args: self.max_spin.config(state="normal" if self.user_type.get() == "premium" else "disabled"))

    def setup_friends_tab(self):
        ttk.Label(self.friends_tab, text="Utilisateur:").pack()
        self.user_combobox = ttk.Combobox(self.friends_tab, state='readonly')
        self.user_combobox.pack()

        self.friends_listbox = tk.Listbox(self.friends_tab)
        self.friends_listbox.pack(fill='both', expand=True, padx=10, pady=10)

        ttk.Label(self.friends_tab, text="Ajouter un ami:").pack()
        self.friend_combobox = ttk.Combobox(self.friends_tab, state='readonly')
        self.friend_combobox.pack()

        ttk.Button(self.friends_tab, text="Ajouter ami", command=self.add_friend).pack(pady=10)

    def setup_posts_tab(self):
        ttk.Label(self.posts_tab, text="Utilisateur:").pack()
        self.post_user_combobox = ttk.Combobox(self.posts_tab, state='readonly')
        self.post_user_combobox.pack()

        ttk.Label(self.posts_tab, text="Contenu:").pack()
        self.post_content = tk.Text(self.posts_tab, height=4)
        self.post_content.pack()

        ttk.Label(self.posts_tab, text="Date (YYYY-MM-DD):").pack()
        self.post_date = ttk.Entry(self.posts_tab)
        self.post_date.insert(0, datetime.now().strftime("%Y-%m-%d"))
        self.post_date.pack()

        ttk.Button(self.posts_tab, text="Publier", command=self.add_post).pack(pady=5)

        self.posts_listbox = tk.Listbox(self.posts_tab)
        self.posts_listbox.pack(expand=True, fill='both', padx=10, pady=10)

    def setup_display_tab(self):
        self.display_text = tk.Text(self.display_tab, wrap="word")
        self.display_text.pack(expand=True, fill='both', padx=10, pady=10)
        ttk.Button(self.display_tab, text="Afficher réseau", command=self.display_network).pack(pady=10)

    def create_user(self):
        nom = self.name_entry.get().strip()
        if not nom:
            messagebox.showerror("Erreur", "Nom requis")
            return

        if self.user_type.get() == "standard":
            user = Utilisateur(nom)
            self.reseau.ajouterUtilisateurStandard(user)
        else:
            try:
                max_amis = int(self.max_spin.get())
                user = UtilisateurPremium(nom, max_amis)
                self.reseau.ajouterUtilisateurPremium(user)
            except ValueError:
                messagebox.showerror("Erreur", "Nombre max invalide")
                return

        self.name_entry.delete(0, 'end')
        self.update_all()
        messagebox.showinfo("Succès", f"Utilisateur '{nom}' créé.")

    def update_all(self):
        users = [u.getNom() for u in self.reseau.getUtilisateurs()]
        self.user_combobox['values'] = users
        self.friend_combobox['values'] = users
        self.post_user_combobox['values'] = users
        self.user_listbox.delete(0, 'end')
        for u in self.reseau.getUtilisateurs():
            prefix = "⭐ " if isinstance(u, UtilisateurPremium) else "👤 "
            self.user_listbox.insert('end', prefix + u.getNom())

    def add_friend(self):
        u_nom = self.user_combobox.get()
        f_nom = self.friend_combobox.get()
        u = next((x for x in self.reseau.getUtilisateurs() if x.getNom() == u_nom), None)
        f = next((x for x in self.reseau.getUtilisateurs() if x.getNom() == f_nom), None)

        if u and f:
            if isinstance(u, UtilisateurPremium):
                if not u.peutAjouterAmi():
                    messagebox.showerror("Erreur", "Limite d'amis atteinte.")
                    return
                if u.ajouterAmiPremium(f):
                    messagebox.showinfo("Succès", "Ami ajouté.")
            else:
                u += f
                messagebox.showinfo("Succès", "Ami ajouté.")
        self.update_all()

    def add_post(self):
        u_nom = self.post_user_combobox.get()
        contenu = self.post_content.get("1.0", "end-1c").strip()
        date = self.post_date.get().strip()

        try:
            datetime.strptime(date, "%Y-%m-%d")
        except:
            messagebox.showerror("Erreur", "Date invalide.")
            return

        u = next((x for x in self.reseau.getUtilisateurs() if x.getNom() == u_nom), None)
        if u:
            u.ajouterPublication(Publication(contenu, date))
            self.post_content.delete("1.0", "end")
            self.update_all()
            messagebox.showinfo("Succès", "Publication ajoutée.")

    def display_network(self):
        self.display_text.delete("1.0", "end")
        self.display_text.insert("end", self.reseau.afficherUtilisateurs())


if __name__ == "__main__":
    print("Lancement de l'application...")
    root = tk.Tk()
    app = ReseauSocialApp(root)
    root.mainloop()


    def add_post(self):
        u_nom = self.post_user_combobox.get()
        contenu = self.post_content.get("1.0", "end-1c").strip()
        date = self.post_date.get().strip()

        try:
            datetime.strptime(date, "%Y-%m-%d")
        except:
            messagebox.showerror("Erreur", "Date invalide.")
            return

        u = next((x for x in self.reseau.getUtilisateurs() if x.getNom() == u_nom), None)
        if u:
            u.ajouterPublication(Publication(contenu, date))
            self.post_content.delete("1.0", "end")
            self.update_all()
            messagebox.showinfo("Succès", "Publication ajoutée.")

    def display_network(self):
        self.display_text.delete("1.0", "end")
        self.display_text.insert("end", self.reseau.afficherUtilisateurs())


if __name__ == "__main__":
    print("Lancement de l'application...")
    root = tk.Tk()
    app = ReseauSocialApp(root)
    root.mainloop()