class Processus:
    def __init__(self, pid, arrivee, duree):
        ''' Constructeur de classe
        pid: (int) l'identification du processus
        arrivee: (int) tick d'arrivée
        duree: (int) duree du processus en cycles '''
        self.pid = pid
        self.arrivee = arrivee
        self.duree = duree

        self.reste_a_faire = self.duree
        self.etat = "Nouveau"

        liste_etats = ['Nouveau', 'Pret', 'Elu', 'Bloqué', "Terminé"]

    def execute_un_cycle(self):
        ''' Mets à jour le reste à faire après l'exécution d'une unité de temps '''
        self.reste_a_faire -= 1

    def change_etat(self, nouvel_etat):
        ''' Change l'état du processus '''
        self.etat = nouvel_etat

    def est_termine(self):
        ''' Renvoie True si le processus est terminé '''
        return self.reste_a_faire == 0

    def __str__(self):
        return str(self.pid)
    def __repr__(self):
        return str(self.pid)
processus = [Processus(1, 0, 5), Processus(2, 1, 3), Processus(3, 2, 6),
             Processus(4, 3, 2), Processus(5, 6, 4)]

class File:
    def __init__(self):
        """Crée une file vide."""
        self.contenu = []

    def enfiler(self, e):
        """Ajoute l'élément e à la fin de la file."""
        self.contenu.append(e)

    def defiler(self):
        """Renvoie et supprime le premier élément de la file."""
        return self.contenu.pop(0)

    def est_vide(self):
        """Renvoie True si la file est vide, False sinon."""
        return self.contenu == []

class RoundRobin:
    def __init__(self, quantum, processus):
        self.quantum = quantum
        self.file = File()
        self.temps = 0
        self.chronogramme = []
        self.a_venir = processus[:]
    def admettre_arrivees(self):
        while self.a_venir != [] and self.a_venir[0].arrivee <= self.temps:
            p = self.a_venir.pop(0)
            p.change_etat("Prêt")
            self.file.enfiler(p)

    def executer(self, p):
        """Fait exécuter le processus p pendant un quantum au plus."""
        p.change_etat("Élu")
        compteur = 0
        while compteur < self.quantum and not p.est_termine():
            self.chronogramme.append(p.pid)
            p.execute_un_cycle()
            self.temps = self.temps + 1
            compteur = compteur + 1
        self.admettre_arrivees()          # les nouveaux arrivés passent AVANT p (règle 4)
        if p.est_termine():
            p.change_etat("Terminé")
        else:
            p.change_etat("Prêt")
            self.file.enfiler(p)          # p est remis à la fin de la file
    def simuler(self):
        """Simule l'ordonnancement complet et renvoie le chronogramme."""
        self.admettre_arrivees()
        while self.a_venir != [] or not self.file.est_vide():
            if self.file.est_vide():
                # aucun processus prêt : le processeur est inactif pendant une unité
                self.chronogramme.append(None)
                self.temps = self.temps + 1
                self.admettre_arrivees()
            else:
                p = self.file.defiler()
                self.executer(p)
        return self.chronogramme

R = RoundRobin(1, processus)
R.simuler()
print(R.chronogramme)