# ============================================================
# magasin.py
# Système de gestion des ventes — GameZone Inc.
# ============================================================
# Ce code a été écrit par un stagiaire. Il fonctionne, mais il
# est difficile à maintenir et à étendre.
# Votre travail : le réusiner en appliquant les patrons appris.
# ============================================================


# ============================================================
# Registre des ventes (liste globale + fonctions libres)
# ============================================================

#_ventes = []   # chaque vente : {"employe": str, "montant": float, "categorie": str}


#def enregistrer_vente(employe_nom: str, montant: float, categorie: str) -> None:
    #_#ventes.append({"employe": employe_nom, "montant": montant, "categorie": categorie})


#def total_par_categorie() -> dict:
    #totaux = {}
    #for v in _ventes:
        #totaux[v["categorie"]] = totaux.get(v["categorie"], 0.0) + v["montant"]
    #return totaux


#def historique() -> list:
    #return list(_ventes)





from abc import ABC, abstractmethod

class ComposantVentes(ABC):

    @abstractmethod
    def ventes_totales(self):
       pass
    @abstractmethod
    def nombre_transactions(self):
       pass



# ============================================================
# Employe
# ============================================================

class Employe(ComposantVentes):
    def __init__(self, nom: str):
        self._nom = nom

    @property
    def nom(self) -> str:
        return self._nom

    def ventes_totales(self) -> float:
        total = 0.0
        for v in _ventes:
            if v["employe"] == self._nom:
                total += v["montant"]
        return total

    def nombre_transactions(self) -> int:
        count = 0
        for v in _ventes:
            if v["employe"] == self._nom:
                count += 1
        return count

    def afficher(self, indent: int = 0) -> None:
        prefix = "  " * indent
        print(f"{prefix}👤 {self._nom} — {self.ventes_totales():.2f} $ ({self.nombre_transactions()} transactions)")


# ============================================================
# Succursale
# ============================================================

class Succursale(ComposantVentes):
    def __init__(self, nom: str):
        self._nom = nom
        self._employes = []

    @property
    def nom(self) -> str:
        return self._nom

    def ajouter_employe(self, employe: Employe) -> None:
        self._employes.append(employe)

   

    def ventes_totales(self) -> float:
          return sum(c.ventes_totales() for c in self._employes)


   

    def nombre_transactions(self) -> int:
               return sum(c.nombre_transactions() for c in self._employes)



    def afficher(self, indent: int = 0) -> None:
        prefix = "  " * indent
        print(f"{prefix}🏬 Succursale : {self._nom} — {self.ventes_totales():.2f} $ ({self.nombre_transactions()} transactions)")
        for e in self._employes:
            e.afficher(indent + 1)


# ============================================================
# Region
# ============================================================

class Region(ComposantVentes):
    def __init__(self, nom: str):
        self._nom = nom
        self._succursales = []

    @property
    def nom(self) -> str:
        return self._nom

    def ajouter_succursale(self, succursale: Succursale) -> None:
        self._succursales.append(succursale)
    
    def ventes_totales(self) -> float:
        return sum(e.ventes_totales() for e in self._succursales)


    def nombre_transactions(self) -> int:
       return sum(e.nombre_transactions() for e in self._succursales)

    def afficher(self, indent: int = 0) -> None:
        prefix = "  " * indent
        print(f"{prefix}🗺️ Région : {self._nom} — {self.ventes_totales():.2f} $ ({self.nombre_transactions()} transactions)")
        for s in self._succursales:
            s.afficher(indent + 1)

# ============================================================
# Compagnie
# ============================================================

class Compagnie(ComposantVentes):
    def __init__(self, nom: str):
        self._nom = nom
        self._regions = []

    @property
    def nom(self) -> str:
        return self._nom

    def ajouter_region(self, region: Region) -> None:
        self._regions.append(region)

    def ventes_totales(self) -> float:
           return sum(e.ventes_totales() for e in self._regions)

    def nombre_transactions(self) -> int:
          return sum(e.nombre_transactions() for e in self._regions)

    def afficher(self, indent: int = 0) -> None:
        prefix = "  " * indent
        print(f"{prefix}🏢 Compagnie : {self._nom} — {self.ventes_totales():.2f} $ ({self.nombre_transactions()} transactions)")
        for r in self._regions:
            r.afficher(indent + 1)


# ============================================================
# Programme principal — pour tester
# ============================================================

#if __name__ == "__main__":
    # Ventes
    #enregistrer_vente("Alice", 59.99, "Jeux vidéo")
    #enregistrer_vente("Alice", 24.50, "Cartes à collectionner")
    #enregistrer_vente("Bob",   89.99, "Jeux vidéo")
    #enregistrer_vente("Carol", 44.00, "Jeux de société")
    #enregistrer_vente("Carol", 12.75, "Cartes à collectionner")

    # Employés
    #alice = Employe("Alice")
    #bob   = Employe("Bob")
    #carol = Employe("Carol")

    # Succursales
    #montreal = Succursale("Montréal-Centre")
    #montreal.ajouter_employe(alice)
    #montreal.ajouter_employe(bob)

    #laval = Succursale("Laval")
    #laval.ajouter_employe(carol)

    # Région et compagnie
    #quebec = Region("Québec")
    #quebec.ajouter_succursale(montreal)
    #quebec.ajouter_succursale(laval)

    #gamezone = Compagnie("GameZone Inc.")
    #gamezone.ajouter_region(quebec)

    # Affichage
    #gamezone.afficher()
    #print()
    #print(f"Ventes totales : {gamezone.ventes_totales():.2f} $")
    #print(f"Nombre de transactions : {gamezone.nombre_transactions()}")
    #print(f"Totaux par catégorie : {total_par_categorie()}")


# ============================================================
# Programme principal — pour tester
# ============================================================
class RegistreVentes:
    def __init__(self):
        self._ventes = []   # chaque vente : {"employe": str, "montant": float, "categorie": str}

    def enregistrer(self, employe_nom: str, montant: float, categorie: str) -> None:
        self._ventes.append({"employe": employe_nom, "montant": montant, "categorie": categorie})

    def total_par_categorie(self) -> dict:
        totaux = {}
        for v in self._ventes:
            totaux[v["categorie"]] = totaux.get(v["categorie"], 0.0) + v["montant"]
        return totaux

    def historique(self) -> list:
        return list(self._ventes)







    

def creer_composant(type_composant: str, donnees: dict) -> ComposantVentes:
    if type_composant == "Employe":
        #return Employe(donnees["nom"])
    elif type_composant == "Succursale":
        return Succursale(donnees["nom"])
    elif type_composant == "Region":
        return Region(donnees["nom"])
    elif type_composant == "Compagnie":
        return Compagnie(donnees["nom"])
    else:
        raise ValueError(f"Type inconnu : {type_composant}")















