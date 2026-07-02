import sys
import sqlite3
from PyQt5.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, 
                             QLabel, QLineEdit, QPushButton, QRadioButton, QDateEdit, 
                             QComboBox, QTableWidget, QTableWidgetItem, QGroupBox, 
                             QMessageBox, QTabWidget, QMenuBar, QMenu, QAction, QFormLayout,
                             QDialog)
from PyQt5.QtCore import QDate, Qt


def create_database():
    """Crée la base de données et les tables si elles n'existent pas"""
    conn = sqlite3.connect('gestion_projets.db')
    cursor = conn.cursor()
    
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS TypeProjet (
        TypeProjet TEXT PRIMARY KEY,
        Libelle TEXT NOT NULL,
        Duree INTEGER NOT NULL
    )
    ''')
    
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS Employe (
        NumEmp INTEGER PRIMARY KEY,
        Nom TEXT NOT NULL,
        Prenom TEXT NOT NULL,
        Sexe TEXT CHECK (Sexe IN ('M', 'F')),
        DNaiss TEXT NOT NULL,
        Fonction TEXT NOT NULL
    )
    ''')
    
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS Projet (
        CodeProjet TEXT PRIMARY KEY,
        TypeProjet TEXT NOT NULL,
        DateDebut TEXT NOT NULL,
        DateFin TEXT NOT NULL,
        FOREIGN KEY (TypeProjet) REFERENCES TypeProjet(TypeProjet)
    )
    ''')
    
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS Inscription (
        NumEmp INTEGER NOT NULL,
        CodeProjet TEXT NOT NULL,
        DateInscription TEXT NOT NULL,
        PRIMARY KEY (NumEmp, CodeProjet),
        FOREIGN KEY (NumEmp) REFERENCES Employe(NumEmp),
        FOREIGN KEY (CodeProjet) REFERENCES Projet(CodeProjet)
    )
    ''')
    
    try:
        cursor.execute("INSERT INTO TypeProjet VALUES ('DEV', 'Développement', 90)")
        cursor.execute("INSERT INTO TypeProjet VALUES ('CONS', 'Consultation', 30)")
        
        cursor.execute("INSERT INTO Employe VALUES (1, 'Dupont', 'Jean', 'M', '1980-05-15', 'Ingénieur')")
        cursor.execute("INSERT INTO Employe VALUES (2, 'Martin', 'Sophie', 'F', '1990-08-22', 'Chef de projet')")
        
        cursor.execute("INSERT INTO Projet VALUES ('PROJ1', 'DEV', '2023-01-01', '2023-03-31')")
        cursor.execute("INSERT INTO Projet VALUES ('PROJ2', 'CONS', '2023-02-01', '2023-02-28')")
        
        cursor.execute("INSERT INTO Inscription VALUES (1, 'PROJ1', '2022-12-15')")
        cursor.execute("INSERT INTO Inscription VALUES (2, 'PROJ2', '2023-01-20')")
        
        conn.commit()
    except sqlite3.IntegrityError:
        conn.rollback()  
    
    conn.close()

class DatabaseManager:
    """Classe pour gérer les interactions avec la base de données"""
    def __init__(self):
        self.conn = sqlite3.connect('gestion_projets.db')
        self.cursor = self.conn.cursor()
    
    def __enter__(self):
        return self
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        self.conn.close()
    
    def get_employes(self):
        """Récupère tous les employés"""
        self.cursor.execute("SELECT * FROM Employe")
        return self.cursor.fetchall()
    
    def add_employe(self, num_emp, nom, prenom, sexe, d_naiss, fonction):
        """Ajoute un nouvel employé"""
        self.cursor.execute(
            "INSERT INTO Employe VALUES (?, ?, ?, ?, ?, ?)",
            (num_emp, nom, prenom, sexe, d_naiss, fonction)
        )
        self.conn.commit()
    
    def update_employe(self, num_emp, nom, prenom, sexe, d_naiss, fonction):
        """Met à jour les informations d'un employé"""
        self.cursor.execute(
            "UPDATE Employe SET Nom=?, Prenom=?, Sexe=?, DNaiss=?, Fonction=? WHERE NumEmp=?",
            (nom, prenom, sexe, d_naiss, fonction, num_emp)
        )
        self.conn.commit()
    
    def search_employes(self, critere, valeur):
        """Recherche des employés selon un critère"""
        query = f"SELECT * FROM Employe WHERE {critere} LIKE ?"
        self.cursor.execute(query, (f'%{valeur}%',))
        return self.cursor.fetchall()
    
    def get_projets(self):
        """Récupère tous les projets"""
        self.cursor.execute("SELECT * FROM Projet")
        return self.cursor.fetchall()
    def add_projet(self, code_projet, type_projet, date_debut, date_fin):
        """Ajoute un nouveau projet"""
        self.cursor.execute(
            "INSERT INTO Projet VALUES (?, ?, ?, ?)",
            (code_projet, type_projet, date_debut, date_fin)
        )
        self.conn.commit()
    
    def get_types_projet(self):
        """Récupère tous les types de projet"""
        self.cursor.execute("SELECT * FROM TypeProjet")
        return self.cursor.fetchall()
    
    def add_type_projet(self, type_projet, libelle, duree):
        """Ajoute un nouveau type de projet"""
        self.cursor.execute(
            "INSERT INTO TypeProjet VALUES (?, ?, ?)",
            (type_projet, libelle, duree)
        )
        self.conn.commit()
    
    def add_inscription(self, num_emp, code_projet, date_inscription):
        """Ajoute une inscription d'employé à un projet"""
        self.cursor.execute(
            "INSERT INTO Inscription VALUES (?, ?, ?)",
            (num_emp, code_projet, date_inscription)
        )
        self.conn.commit()
    
    def get_inscriptions_by_projet(self, code_projet, date_debut, date_fin):
        """Récupère les inscriptions pour un projet et une période donnés"""
        query = """
        SELECT e.* FROM Employe e
        JOIN Inscription i ON e.NumEmp = i.NumEmp
        WHERE i.CodeProjet = ? AND i.DateInscription BETWEEN ? AND ?
        """
        self.cursor.execute(query, (code_projet, date_debut, date_fin))
        return self.cursor.fetchall()


class AjouterEmployeDialog(QDialog):
    """Fenêtre pour ajouter un nouvel employé"""
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Ajouter Employé")
        self.setGeometry(200, 200, 400, 300)
        
        layout = QVBoxLayout()
        form_layout = QFormLayout()
        
        self.num_emp_input = QLineEdit()
        self.nom_input = QLineEdit()
        self.prenom_input = QLineEdit()
        
        sexe_group = QWidget()
        sexe_layout = QHBoxLayout()
        self.masculin_radio = QRadioButton("Masculin")
        self.feminin_radio = QRadioButton("Féminin")
        sexe_layout.addWidget(self.masculin_radio)
        sexe_layout.addWidget(self.feminin_radio)
        sexe_group.setLayout(sexe_layout)
        
        self.d_naiss_input = QDateEdit()
        self.d_naiss_input.setCalendarPopup(True)
        self.d_naiss_input.setDate(QDate.currentDate().addYears(-30))
        
        self.fonction_input = QLineEdit()
        
        form_layout.addRow("Numéro Employé:", self.num_emp_input)
        form_layout.addRow("Nom:", self.nom_input)
        form_layout.addRow("Prénom:", self.prenom_input)
        form_layout.addRow("Sexe:", sexe_group)
        form_layout.addRow("Date de naissance:", self.d_naiss_input)
        form_layout.addRow("Fonction:", self.fonction_input)
        
        btn_layout = QHBoxLayout()
        ajouter_btn = QPushButton("Ajouter")
        ajouter_btn.clicked.connect(self.ajouter_employe)
        annuler_btn = QPushButton("Annuler")
        annuler_btn.clicked.connect(self.reject)
        
        btn_layout.addWidget(ajouter_btn)
        btn_layout.addWidget(annuler_btn)
        
        layout.addLayout(form_layout)
        layout.addLayout(btn_layout)
        self.setLayout(layout)
    
    def ajouter_employe(self):
        """Valide et enregistre le nouvel employé"""
        num_emp = self.num_emp_input.text()
        nom = self.nom_input.text()
        prenom = self.prenom_input.text()
        
        if self.masculin_radio.isChecked():
            sexe = "M"
        elif self.feminin_radio.isChecked():
            sexe = "F"
        else:
            QMessageBox.warning(self, "Erreur", "Veuillez sélectionner un sexe")
            return
        
        d_naiss = self.d_naiss_input.date().toString("yyyy-MM-dd")
        fonction = self.fonction_input.text()
        
        if not all([num_emp, nom, prenom, fonction]):
            QMessageBox.warning(self, "Erreur", "Tous les champs sont obligatoires")
            return
        
        try:
            num_emp = int(num_emp)
        except ValueError:
            QMessageBox.warning(self, "Erreur", "Le numéro employé doit être un nombre")
            return
        
        try:
            with DatabaseManager() as db:
                db.add_employe(num_emp, nom, prenom, sexe, d_naiss, fonction)
            QMessageBox.information(self, "Succès", "Employé ajouté avec succès")
            self.accept()
        except sqlite3.IntegrityError:
            QMessageBox.warning(self, "Erreur", "Un employé avec ce numéro existe déjà")

class AjouterProjetDialog(QDialog):
    """Fenêtre pour ajouter un nouveau projet"""
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Ajouter Projet")
        self.setGeometry(200, 200, 400, 300)
        
        layout = QVBoxLayout()
        form_layout = QFormLayout()
        
        self.code_projet_input = QLineEdit()
        
        self.type_projet_combo = QComboBox()
        with DatabaseManager() as db:
            types = db.get_types_projet()
            for type_p in types:
                self.type_projet_combo.addItem(type_p[1], type_p[0])
        
        self.date_debut_input = QDateEdit()
        self.date_debut_input.setCalendarPopup(True)
        self.date_debut_input.setDate(QDate.currentDate())
        
        self.date_fin_input = QDateEdit()
        self.date_fin_input.setCalendarPopup(True)
        self.date_fin_input.setDate(QDate.currentDate().addDays(30))
        
        form_layout.addRow("Code Projet:", self.code_projet_input)
        form_layout.addRow("Type Projet:", self.type_projet_combo)
        form_layout.addRow("Date Début:", self.date_debut_input)
        form_layout.addRow("Date Fin:", self.date_fin_input)
        
        btn_layout = QHBoxLayout()
        ajouter_type_btn = QPushButton("Ajouter Type")
        ajouter_type_btn.clicked.connect(self.show_ajouter_type)
        valider_btn = QPushButton("Valider")
        valider_btn.clicked.connect(self.ajouter_projet)
        annuler_btn = QPushButton("Annuler")
        annuler_btn.clicked.connect(self.reject)
        
        btn_layout.addWidget(ajouter_type_btn)
        btn_layout.addWidget(valider_btn)
        btn_layout.addWidget(annuler_btn)
        
        layout.addLayout(form_layout)
        layout.addLayout(btn_layout)
        self.setLayout(layout)
    
    def show_ajouter_type(self):
        """Ouvre la fenêtre pour ajouter un type de projet"""
        dialog = AjouterTypeDialog(self)
        if dialog.exec_() == QDialog.Accepted:
            self.type_projet_combo.clear()
            with DatabaseManager() as db:
                types = db.get_types_projet()
                for type_p in types:
                    self.type_projet_combo.addItem(type_p[1], type_p[0])
    
    def ajouter_projet(self):
        """Valide et enregistre le nouveau projet"""
        code_projet = self.code_projet_input.text()
        type_projet = self.type_projet_combo.currentData()
        date_debut = self.date_debut_input.date().toString("yyyy-MM-dd")
        date_fin = self.date_fin_input.date().toString("yyyy-MM-dd")
        
        if not all([code_projet, type_projet]):
            QMessageBox.warning(self, "Erreur", "Tous les champs sont obligatoires")
            return
        
        try:
            with DatabaseManager() as db:
                db.add_projet(code_projet, type_projet, date_debut, date_fin)
            QMessageBox.information(self, "Succès", "Projet ajouté avec succès")
            self.accept()
        except sqlite3.IntegrityError:
            QMessageBox.warning(self, "Erreur", "Un projet avec ce code existe déjà")

class AjouterTypeDialog(QDialog):
    """Fenêtre pour ajouter un type de projet"""
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Ajouter Type")
        self.setGeometry(200, 200, 400, 200)
        
        layout = QVBoxLayout()
        form_layout = QFormLayout()
        
        self.type_input = QLineEdit()
        self.libelle_input = QLineEdit()
        self.duree_input = QLineEdit()
        
        form_layout.addRow("Type Projet:", self.type_input)
        form_layout.addRow("Libellé Projet:", self.libelle_input)
        form_layout.addRow("Durée Projet (jours):", self.duree_input)
        
        btn_layout = QHBoxLayout()
        valider_btn = QPushButton("Valider")
        valider_btn.clicked.connect(self.ajouter_type)
        annuler_btn = QPushButton("Annuler")
        annuler_btn.clicked.connect(self.reject)
        
        btn_layout.addWidget(valider_btn)
        btn_layout.addWidget(annuler_btn)
        
        layout.addLayout(form_layout)
        layout.addLayout(btn_layout)
        self.setLayout(layout)
    
    def ajouter_type(self):
        """Valide et enregistre le nouveau type de projet"""
        type_projet = self.type_input.text()
        libelle = self.libelle_input.text()
        duree = self.duree_input.text()
        
        if not all([type_projet, libelle, duree]):
            QMessageBox.warning(self, "Erreur", "Tous les champs sont obligatoires")
            return
        
        try:
            duree = int(duree)
        except ValueError:
            QMessageBox.warning(self, "Erreur", "La durée doit être un nombre")
            return
        
        try:
            with DatabaseManager() as db:
                db.add_type_projet(type_projet, libelle, duree)
            QMessageBox.information(self, "Succès", "Type de projet ajouté avec succès")
            self.accept()
        except sqlite3.IntegrityError:
            QMessageBox.warning(self, "Erreur", "Ce type de projet existe déjà")

class ChercherEmployeDialog(QDialog):
    """Fenêtre pour rechercher des employés"""
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Chercher Employé")
        self.setGeometry(200, 200, 600, 400)
        
        layout = QVBoxLayout()
        
        criteres_group = QGroupBox("Critères de recherche")
        criteres_layout = QHBoxLayout()
        
        self.nom_radio = QRadioButton("Nom")
        self.prenom_radio = QRadioButton("Prénom")
        self.fonction_radio = QRadioButton("Fonction")
        
        criteres_layout.addWidget(self.nom_radio)
        criteres_layout.addWidget(self.prenom_radio)
        criteres_layout.addWidget(self.fonction_radio)
        criteres_group.setLayout(criteres_layout)
        
        self.recherche_input = QLineEdit()
        
        rechercher_btn = QPushButton("Rechercher")
        rechercher_btn.clicked.connect(self.rechercher_employes)
        
        self.resultats_table = QTableWidget()
        self.resultats_table.setColumnCount(6)
        self.resultats_table.setHorizontalHeaderLabels(["Numéro", "Nom", "Prénom", "Sexe", "Date Naiss", "Fonction"])
        self.resultats_table.setEditTriggers(QTableWidget.NoEditTriggers)
        
        fermer_btn = QPushButton("Fermer")
        fermer_btn.clicked.connect(self.reject)
        
        layout.addWidget(criteres_group)
        layout.addWidget(self.recherche_input)
        layout.addWidget(rechercher_btn)
        layout.addWidget(self.resultats_table)
        layout.addWidget(fermer_btn)
        self.setLayout(layout)
    
    def rechercher_employes(self):
        """Effectue la recherche selon les critères sélectionnés"""
        if self.nom_radio.isChecked():
            critere = "Nom"
        elif self.prenom_radio.isChecked():
            critere = "Prenom"
        elif self.fonction_radio.isChecked():
            critere = "Fonction"
        else:
            QMessageBox.warning(self, "Erreur", "Veuillez sélectionner un critère de recherche")
            return
        
        valeur = self.recherche_input.text()
        if not valeur:
            QMessageBox.warning(self, "Erreur", "Veuillez entrer une valeur de recherche")
            return
        
        with DatabaseManager() as db:
            employes = db.search_employes(critere, valeur)
        
        self.resultats_table.setRowCount(len(employes))
        for row, emp in enumerate(employes):
            self.resultats_table.setItem(row, 0, QTableWidgetItem(str(emp[0])))
            self.resultats_table.setItem(row, 1, QTableWidgetItem(emp[1]))
            self.resultats_table.setItem(row, 2, QTableWidgetItem(emp[2]))
            self.resultats_table.setItem(row, 3, QTableWidgetItem(emp[3]))
            self.resultats_table.setItem(row, 4, QTableWidgetItem(emp[4]))
            self.resultats_table.setItem(row, 5, QTableWidgetItem(emp[5]))

class ModifierEmployeDialog(QDialog):
    """Fenêtre pour modifier un employé existant"""
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Modifier Employé")
        self.setGeometry(200, 200, 400, 400)
        
        layout = QVBoxLayout()
        
        selection_group = QGroupBox("Sélectionner un employé")
        selection_layout = QVBoxLayout()
        
        self.employe_combo = QComboBox()
        with DatabaseManager() as db:
            employes = db.get_employes()
            for emp in employes:
                self.employe_combo.addItem(f"{emp[1]} {emp[2]}", emp)
        
        selection_layout.addWidget(self.employe_combo)
        selection_group.setLayout(selection_layout)
        
        form_group = QGroupBox("Employé")
        form_layout = QFormLayout()
        
        self.num_emp_input = QLineEdit()
        self.num_emp_input.setReadOnly(True)
        self.nom_input = QLineEdit()
        self.prenom_input = QLineEdit()
        
        sexe_group = QWidget()
        sexe_layout = QHBoxLayout()
        self.masculin_radio = QRadioButton("Masculin")
        self.feminin_radio = QRadioButton("Féminin")
        sexe_layout.addWidget(self.masculin_radio)
        sexe_layout.addWidget(self.feminin_radio)
        sexe_group.setLayout(sexe_layout)
        
        self.d_naiss_input = QDateEdit()
        self.d_naiss_input.setCalendarPopup(True)
        
        self.fonction_input = QLineEdit()
        
        form_layout.addRow("Numéro Employé:", self.num_emp_input)
        form_layout.addRow("Nom:", self.nom_input)
        form_layout.addRow("Prénom:", self.prenom_input)
        form_layout.addRow("Sexe:", sexe_group)
        form_layout.addRow("Date de naissance:", self.d_naiss_input)
        form_layout.addRow("Fonction:", self.fonction_input)
        form_group.setLayout(form_layout)
        
        btn_layout = QHBoxLayout()
        appliquer_btn = QPushButton("Appliquer modifications")
        appliquer_btn.clicked.connect(self.modifier_employe)
        annuler_btn = QPushButton("Annuler")
        annuler_btn.clicked.connect(self.reject)
        
        btn_layout.addWidget(appliquer_btn)
        btn_layout.addWidget(annuler_btn)
        
        self.employe_combo.currentIndexChanged.connect(self.update_employe_info)
        
        layout.addWidget(selection_group)
        layout.addWidget(form_group)
        layout.addLayout(btn_layout)
        self.setLayout(layout)
    
    def update_employe_info(self, index):
        """Met à jour les champs avec les informations de l'employé sélectionné"""
        if index >= 0:
            emp = self.employe_combo.itemData(index)
            self.num_emp_input.setText(str(emp[0]))
            self.nom_input.setText(emp[1])
            self.prenom_input.setText(emp[2])
            
            if emp[3] == "M":
                self.masculin_radio.setChecked(True)
            else:
                self.feminin_radio.setChecked(True)
            
            self.d_naiss_input.setDate(QDate.fromString(emp[4], "yyyy-MM-dd"))
            self.fonction_input.setText(emp[5])
    
    def modifier_employe(self):
        """Valide et enregistre les modifications de l'employé"""
        num_emp = self.num_emp_input.text()
        nom = self.nom_input.text()
        prenom = self.prenom_input.text()
        
        if self.masculin_radio.isChecked():
            sexe = "M"
        elif self.feminin_radio.isChecked():
            sexe = "F"
        else:
            QMessageBox.warning(self, "Erreur", "Veuillez sélectionner un sexe")
            return
        
        d_naiss = self.d_naiss_input.date().toString("yyyy-MM-dd")
        fonction = self.fonction_input.text()
        
        if not all([num_emp, nom, prenom, fonction]):
            QMessageBox.warning(self, "Erreur", "Tous les champs sont obligatoires")
            return
        
        try:
            num_emp = int(num_emp)
        except ValueError:
            QMessageBox.warning(self, "Erreur", "Le numéro employé doit être un nombre")
            return
        
        try:
            with DatabaseManager() as db:
                db.update_employe(num_emp, nom, prenom, sexe, d_naiss, fonction)
            QMessageBox.information(self, "Succès", "Employé modifié avec succès")
            self.accept()
        except Exception as e:
            QMessageBox.warning(self, "Erreur", f"Une erreur est survenue: {str(e)}")

class MainWindow(QMainWindow):
    """Fenêtre principale de l'application"""
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Gestion des Affectations de Projet")
        self.setGeometry(100, 100, 800, 600)
        
        create_database()
        
        self.init_ui()
        self.init_menu()
    
    def init_menu(self):
        """Initialise le menu principal"""
        menubar = self.menuBar()
        
        fichier_menu = menubar.addMenu('Fichier')
        
        ajouter_employe_action = QAction('Ajouter Employé', self)
        ajouter_employe_action.triggered.connect(self.show_ajouter_employe)
        fichier_menu.addAction(ajouter_employe_action)
        
        ajouter_projet_action = QAction('Ajouter Projet', self)
        ajouter_projet_action.triggered.connect(self.show_ajouter_projet)
        fichier_menu.addAction(ajouter_projet_action)
        
        consulter_employe_action = QAction('Consulter Employé', self)
        consulter_employe_action.triggered.connect(self.show_chercher_employe)
        fichier_menu.addAction(consulter_employe_action)
        
        date_action = QAction(f"Date: {QDate.currentDate().toString('dd/MM/yyyy')}", self)
        date_action.setEnabled(False)
        fichier_menu.addAction(date_action)
        
        modifier_menu = menubar.addMenu('Modifier')
        
        modifier_employe_action = QAction('Modifier Employé', self)
        modifier_employe_action.triggered.connect(self.show_modifier_employe)
        modifier_menu.addAction(modifier_employe_action)
    
    def init_ui(self):
        """Initialise l'interface utilisateur principale"""
        self.tabs = QTabWidget()
        self.setCentralWidget(self.tabs)
        
        accueil_tab = QWidget()
        accueil_layout = QVBoxLayout()
        accueil_layout.addWidget(QLabel("Bienvenue dans l'application de gestion des affectations de projet"))
        accueil_tab.setLayout(accueil_layout)
        self.tabs.addTab(accueil_tab, "Accueil")
        
        self.init_ajouter_inscription_tab()
        
        self.init_ajouter_type_tab()
        
        self.init_consulter_projet_tab()
    
    def init_ajouter_inscription_tab(self):
        """Initialise l'onglet pour ajouter des inscriptions"""
        tab = QWidget()
        layout = QVBoxLayout()
        
        projet_group = QGroupBox("Projet")
        projet_layout = QFormLayout()
        
        self.projet_combo = QComboBox()
        with DatabaseManager() as db:
            projets = db.get_projets()
            for projet in projets:
                self.projet_combo.addItem(projet[0], projet)
        
        self.date_debut_inscription = QDateEdit()
        self.date_debut_inscription.setCalendarPopup(True)
        self.date_fin_inscription = QDateEdit()
        self.date_fin_inscription.setCalendarPopup(True)
        
        self.date_inscription = QDateEdit()
        self.date_inscription.setCalendarPopup(True)
        self.date_inscription.setDate(QDate.currentDate())
        
        projet_layout.addRow("Code Projet:", self.projet_combo)
        projet_layout.addRow("Du:", self.date_debut_inscription)
        projet_layout.addRow("Au:", self.date_fin_inscription)
        projet_layout.addRow("Date D'inscription:", self.date_inscription)
        projet_group.setLayout(projet_layout)
        
        employe_group = QGroupBox("Employé")
        employe_layout = QFormLayout()
        
        self.employe_combo = QComboBox()
        with DatabaseManager() as db:
            employes = db.get_employes()
            for emp in employes:
                self.employe_combo.addItem(f"{emp[1]} {emp[2]}", emp)
        
        self.employe_num = QLineEdit()
        self.employe_num.setReadOnly(True)
        self.employe_nom = QLineEdit()
        self.employe_nom.setReadOnly(True)
        self.employe_prenom = QLineEdit()
        self.employe_prenom.setReadOnly(True)
        self.employe_fonction = QLineEdit()
        self.employe_fonction.setReadOnly(True)
        
        employe_layout.addRow("Employé:", self.employe_combo)
        employe_layout.addRow("Numéro:", self.employe_num)
        employe_layout.addRow("Nom:", self.employe_nom)
        employe_layout.addRow("Prénom:", self.employe_prenom)
        employe_layout.addRow("Fonction:", self.employe_fonction)
        employe_group.setLayout(employe_layout)
        
        btn_layout = QHBoxLayout()
        nouveau_btn = QPushButton("Nouveau Employé")
        nouveau_btn.clicked.connect(self.show_ajouter_employe)
        valider_btn = QPushButton("Validation")
        valider_btn.clicked.connect(self.valider_inscription)
        retour_btn = QPushButton("Retour")
        retour_btn.clicked.connect(lambda: self.tabs.setCurrentIndex(0))
        
        btn_layout.addWidget(nouveau_btn)
        btn_layout.addWidget(valider_btn)
        btn_layout.addWidget(retour_btn)
        
        self.employe_combo.currentIndexChanged.connect(self.update_employe_info)
        
        layout.addWidget(projet_group)
        layout.addWidget(employe_group)
        layout.addLayout(btn_layout)
        tab.setLayout(layout)
        self.tabs.addTab(tab, "Ajouter Inscription")
    
    def update_employe_info(self, index):
        """Met à jour les informations de l'employé sélectionné"""
        if index >= 0:
            emp = self.employe_combo.itemData(index)
            self.employe_num.setText(str(emp[0]))
            self.employe_nom.setText(emp[1])
            self.employe_prenom.setText(emp[2])
            self.employe_fonction.setText(emp[5])
    
    def init_ajouter_type_tab(self):
        """Initialise l'onglet pour ajouter des types de projet"""
        tab = QWidget()
        layout = QVBoxLayout()
        
        type_group = QGroupBox("Type Projet")
        type_layout = QFormLayout()
        
        self.type_projet_input = QLineEdit()
        self.libelle_projet_input = QLineEdit()
        self.duree_projet_input = QLineEdit()
        
        type_layout.addRow("Type Projet:", self.type_projet_input)
        type_layout.addRow("Libellé Projet:", self.libelle_projet_input)
        type_layout.addRow("Durée Projet (jours):", self.duree_projet_input)
        type_group.setLayout(type_layout)
        
        btn_layout = QHBoxLayout()
        valider_btn = QPushButton("Valider")
        valider_btn.clicked.connect(self.ajouter_type_projet)
        annuler_btn = QPushButton("Annuler")
        annuler_btn.clicked.connect(lambda: self.tabs.setCurrentIndex(0))
        
        btn_layout.addWidget(valider_btn)
        btn_layout.addWidget(annuler_btn)
        
        layout.addWidget(type_group)
        layout.addLayout(btn_layout)
        tab.setLayout(layout)
        self.tabs.addTab(tab, "Ajouter Type")
    
    def init_consulter_projet_tab(self):
        """Initialise l'onglet pour consulter les projets"""
        tab = QWidget()
        layout = QVBoxLayout()
        
        projet_group = QGroupBox("Projet")
        projet_layout = QFormLayout()
        
        self.projet_consulter_combo = QComboBox()
        with DatabaseManager() as db:
            projets = db.get_projets()
            for projet in projets:
                self.projet_consulter_combo.addItem(projet[0], projet)
        
        self.date_debut_consulter = QDateEdit()
        self.date_debut_consulter.setCalendarPopup(True)
        self.date_fin_consulter = QDateEdit()
        self.date_fin_consulter.setCalendarPopup(True)
        
        projet_layout.addRow("Projet:", self.projet_consulter_combo)
        projet_layout.addRow("Du:", self.date_debut_consulter)
        projet_layout.addRow("Au:", self.date_fin_consulter)
        projet_group.setLayout(projet_layout)
        
        self.inscrits_table = QTableWidget()
        self.inscrits_table.setColumnCount(5)
        self.inscrits_table.setHorizontalHeaderLabels(["Numéro", "Nom", "Prénom", "Fonction", "Date Inscription"])
        self.inscrits_table.setEditTriggers(QTableWidget.NoEditTriggers)
        
        btn_layout = QHBoxLayout()
        lister_btn = QPushButton("Lister les inscrits")
        lister_btn.clicked.connect(self.lister_inscrits)
        nouvelle_inscription_btn = QPushButton("Nouvelle inscription")
        nouvelle_inscription_btn.clicked.connect(lambda: self.tabs.setCurrentIndex(1))
        fermer_btn = QPushButton("Fermer")
        fermer_btn.clicked.connect(lambda: self.tabs.setCurrentIndex(0))
        btn_layout.addWidget(lister_btn)
        btn_layout.addWidget(nouvelle_inscription_btn)
        btn_layout.addWidget(fermer_btn)
        
        layout.addWidget(projet_group)
        layout.addWidget(self.inscrits_table)
        layout.addLayout(btn_layout)
        tab.setLayout(layout)
        self.tabs.addTab(tab, "Consulter Projet")
    
    def lister_inscrits(self):
        """Liste les employés inscrits à un projet pour une période donnée"""
        code_projet = self.projet_consulter_combo.currentText()
        date_debut = self.date_debut_consulter.date().toString("yyyy-MM-dd")
        date_fin = self.date_fin_consulter.date().toString("yyyy-MM-dd")
        
        with DatabaseManager() as db:
            inscrits = db.get_inscriptions_by_projet(code_projet, date_debut, date_fin)
        
        self.inscrits_table.setRowCount(len(inscrits))
        for row, emp in enumerate(inscrits):
            self.inscrits_table.setItem(row, 0, QTableWidgetItem(str(emp[0])))
            self.inscrits_table.setItem(row, 1, QTableWidgetItem(emp[1]))
            self.inscrits_table.setItem(row, 2, QTableWidgetItem(emp[2]))
            self.inscrits_table.setItem(row, 3, QTableWidgetItem(emp[5]))
    
    def show_ajouter_employe(self):
        """Affiche la fenêtre pour ajouter un employé"""
        dialog = AjouterEmployeDialog(self)
        if dialog.exec_() == QDialog.Accepted:
            self.employe_combo.clear()
            with DatabaseManager() as db:
                employes = db.get_employes()
                for emp in employes:
                    self.employe_combo.addItem(f"{emp[1]} {emp[2]}", emp)
    
    def show_ajouter_projet(self):
        """Affiche la fenêtre pour ajouter un projet"""
        dialog = AjouterProjetDialog(self)
        if dialog.exec_() == QDialog.Accepted:
            self.projet_combo.clear()
            self.projet_consulter_combo.clear()
            with DatabaseManager() as db:
                projets = db.get_projets()
                for projet in projets:
                    self.projet_combo.addItem(projet[0], projet)
                    self.projet_consulter_combo.addItem(projet[0], projet)
    
    def show_chercher_employe(self):
        """Affiche la fenêtre pour rechercher des employés"""
        dialog = ChercherEmployeDialog(self)
        dialog.exec_()
    
    def show_modifier_employe(self):
        """Affiche la fenêtre pour modifier un employé"""
        dialog = ModifierEmployeDialog(self)
        dialog.exec_()
    
    def valider_inscription(self):
        """Valide et enregistre une nouvelle inscription"""
        num_emp = self.employe_num.text()
        code_projet = self.projet_combo.currentText()
        date_inscription = self.date_inscription.date().toString("yyyy-MM-dd")
        
        if not num_emp or not code_projet:
            QMessageBox.warning(self, "Erreur", "Veuillez sélectionner un employé et un projet")
            return
        
        try:
            with DatabaseManager() as db:
                db.add_inscription(int(num_emp), code_projet, date_inscription)
            QMessageBox.information(self, "Succès", "Inscription ajoutée avec succès")
        except sqlite3.IntegrityError:
            QMessageBox.warning(self, "Erreur", "Cet employé est déjà inscrit à ce projet")
    
    def ajouter_type_projet(self):
        """Valide et enregistre un nouveau type de projet"""
        type_projet = self.type_projet_input.text()
        libelle = self.libelle_projet_input.text()
        duree = self.duree_projet_input.text()
        
        if not type_projet or not libelle or not duree:
            QMessageBox.warning(self, "Erreur", "Tous les champs sont obligatoires")
            return
        
        try:
            duree = int(duree)
        except ValueError:
            QMessageBox.warning(self, "Erreur", "La durée doit être un nombre")
            return
        
        try:
            with DatabaseManager() as db:
                db.add_type_projet(type_projet, libelle, duree)
            QMessageBox.information(self, "Succès", "Type de projet ajouté avec succès")
            self.type_projet_input.clear()
            self.libelle_projet_input.clear()
            self.duree_projet_input.clear()
        except sqlite3.IntegrityError:
            QMessageBox.warning(self, "Erreur", "Ce type de projet existe déjà")

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec_())