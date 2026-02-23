

class Process():
    number_process = 0
    COLOR = ["red","green","blue","yellow","orange","gray","purple","brown","pink","dodgerblue"]
    def __init__(self,arrivee,duree) -> None:
        Process.number_process += 1
        self.name = f"P{Process.number_process}"
        self.date_arrivee = arrivee
        self.duree = duree
        self.en_cours_execution =  False
        self.temps_execution_courant = 0
        #info de fin
        self.date_fin = 0
        self.temps_attente = 0
        self.temps_rotation = 0
        #info d'affichage
        self.color = Process.COLOR[(Process.number_process)%10]

    def temps_restant(self):
        return self.duree - self.temps_execution_courant
    
    def est_termine(self):
        return self.temps_execution_courant == self.duree
    
    def restart(self):
        self.temps_execution_courant = 0
        self.date_fin = 0
        self.temps_attente = 0
        self.temps_rotation = 0

    def __str__(self) -> str:
        return(f"{self.name}:Arrivee:{self.date_arrivee}:Duree:{self.duree}")

#fonctions pour la page principales
#creation de processus  
def create_process(l:list[str]):
    '''cree une file d'attente en fonction des informations d'entree'''
    duree = l[1].split('-')
    file_attente = []
    quantum = int(l[2])
    for i in range(int(l[0])):
        p = Process(0,int(duree[i]))
        file_attente.append(p)
    return file_attente,quantum

#ajout de processus
def ajout_processus(d: str, t: int, file_attente: list[Process], process_list: list[str] = None):
    '''Ajoute des processus dans la file d'attente'''
    if process_list is None:
        process_list = []
    duree = d.split('-')
    for i in range(len(duree)):
        p = Process(t, int(duree[i]))
        file_attente.append(p)
        process_list.append(p.name)



#Fonction pour la page finale
def Round_Robin(file:list[Process],q):
    '''Round robin instantanee'''
    file_attente = [i for i in file]
    file_attente.sort(key=lambda p: p.date_arrivee)#classer par t
    quantum = q
    t = 0
    gantt = [] #variable pour le dessin du diagramme de gantt
    table = [] #variable pour le dessins du tableau final
    #temps que la file d'attente nest pas vide
    while(file_attente):
        #le processus en tete passe a l'etat actif
        processus_courant = file_attente[0]
        processus_courant.en_cours_execution = True
        #si le temps restant du processus de tete est inferieur au quantum il sera acheve durant cette iteration
        if(processus_courant.temps_restant() <= quantum):
            gantt.append((processus_courant.name,t,processus_courant.temps_restant(),processus_courant.color))
            t += processus_courant.temps_restant()
            processus_courant.temps_execution_courant += processus_courant.temps_restant()
            processus_courant.en_cours_execution = False
            processus_courant.date_fin = t
            processus_courant.temps_rotation = processus_courant.date_fin - processus_courant.date_arrivee
            processus_courant.temps_attente = processus_courant.temps_rotation - processus_courant.duree
            table.append([processus_courant.name,processus_courant.date_arrivee,processus_courant.duree,processus_courant.date_fin,processus_courant.temps_attente,processus_courant.temps_rotation])
            file_attente.pop(0) #on retire le processus
            
        #sinon on execute pour un quantum et il va a la queue
        else:
            gantt.append((processus_courant.name,t,quantum,processus_courant.color))
            t += quantum
            processus_courant.temps_execution_courant += quantum
            processus_courant.en_cours_execution = False
            file_attente = file_attente[1:] + file_attente[:1]#right shift : [1,2,3,4] --> [2,3,4,1]
    
    gantt.sort(key=lambda p: p[0])#classer par nom
    table.sort(key = lambda i: i[0])#classer par nom
    return gantt,table

def slice_in_time_line(gantt):
    '''Rnvoie le processus en cours d'execution a chaque instant t'''
    g = [i for i in gantt]
    g.sort(key=lambda p: p[1])#classer par t
    timeline = []
    for i in g:
        for t in range(i[1],i[1]+i[2]):
            timeline.append((t,i[0]))
    return timeline

def get_finish_time(table):
    '''Renvoie le temps de fin de chaque processus'''
    return [i[3] for i in table]

def count_process_until(timeline,process,t):
    '''conter le nombre de fois qu'apparait le processus process dans timeline jusqua l'instant t'''
    return sum(1 for time,p in timeline if time <= t and p==process)

def get_percentage(timeline,process,t,fileatt):
    '''renvoie le pourcentage du processus process'''
    index = int(process[1:])-1
    return (count_process_until(timeline,process,t)/fileatt[index].duree) * 100


def redim(process):
    '''renvoie la largeur des rectangles et l'espacement entre chaque rectangle en fonction du nombre de processus'''
    if(len(process) < 8):
        esp = 60
        larg = 40
    elif(len(process) < 10):
        esp = 50
        larg = 40
    elif(len(process ) < 12):
        esp = 40
        larg = 30
    elif(len(process ) < 14):
        esp = 30
        larg = 20
    elif(len(process) < 16):
        esp = 28
        larg = 20
    elif(len(process) <= 16):
        esp = 24
        larg = 20
    else:
        esp = 20
        larg = 20
    return esp,larg





    

