
import tkinter as tk
import tkinter.ttk as tkk
from core import *
import globals
class page_principal(tk.Tk):
    def __init__(self):
        super().__init__()
        self.geometry("800x720")
        self.title ("Round robin")
        self.style = tkk.Style()
        self.style.theme_use('clam')
        #couleur pour les progress bars
        self.style.configure("red.Horizontal.TProgressbar",throughcolor='white',background='red')
        self.style.configure("green.Horizontal.TProgressbar",throughcolor='white',background='green')
        self.style.configure("gray.Horizontal.TProgressbar",throughcolor='white',background='gray')
        
        self.resizable = (False,False)
        #variable Round Robin
        self.fileatt,self.q = create_process(globals.simulation_data) # type: ignore  
        self.process = [i.name for i in self.fileatt] #liste contenant le nom des processus
        self.gantt,self.table = Round_Robin(self.fileatt,self.q) #execution du round robin
        self.timeline = slice_in_time_line(self.gantt)#calcul des unites de temps
        self.finish_time = get_finish_time(self.table)#calcul des temps de fin
        globals.gantt = self.gantt #enregistrement de gantt et table pour les stats de fin
        globals.table = self.table
        #
        self.t = -1 # ca rend mieux de commencer par -1
       
        self.process_rect = []#rectangles des processus
        self.label_process = [] #label des processus
        self.line1  = []#lignes CPU a x
        self.line2 = []#lignes x a Processus
        self.label_bar = []#label des progress bars
        self.progress_bar = []#progress bars
        self.pourcentage = []#pourcentage 
        self.validate_duree = self.register(self.verify_duree) #validation de la duree
        #T
        self.label_t = tkk.Label(self,text=f"T = {self.t}",font=("algerian",14))
        self.label_t.place(x=10,y=10)
        #duree
        self.label_duree = tkk.Label(self,text="Duree: ",font=("century gothic",12))
        self.label_duree.place(x=10,y=40)
        self.entry_duree = tkk.Entry(self,validate="key",validatecommand=(self.validate_duree,"%P"))
        self.entry_duree.place(x=70,y=40)
        #Entree duree
        self.bind("<Return>", self.nouveau_process)#quand on clique entree la fonction  nouveau_process s'execute
        
        #appel des fonctions
        self.draw_widget()
        self.update_time()
        self.animation()
    
    def verify_duree(self,value:str):
        return value.isdigit() or value == "" or all((i.isdigit() or i=="") for i in value.split('-'))
    
    def draw_widget(self):
        #canvas
        self.canva = tk.Canvas(self,bg='white',height=450,width=800)
        self.canva.place(x=0,y=70)
        #indicateur
        self.indic_duree = self.canva.create_rectangle(52,5,65,18,fill='white')
        #CPU
        self.cpu_rect = self.canva.create_rectangle(100,175,300,275,fill='white')
        self.label_cpu = self.canva.create_text(200,225,text='CPU',font=("century gothic",20))

        #processes
        self.draw_process()
        #progress_bar
        self.draw_progress_bar()

        
    def draw_process(self):
        esp,larg = redim(self.process)#calcul des proportions
        if (len(self.process) % 2 == 0 ):
            n = int (len(self.process)/2 - 1)
            for i in range(0,len(self.process)):
                self.process_rect.append(self.canva.create_rectangle(600,(175-(esp*n))+(esp*i),700,((175+larg)-(esp*n))+(esp*i),fill="red"))
                self.label_process.append(self.canva.create_text(650,((175+larg/2)-(esp*n))+(esp*i),text=f"P{i+1}",font=("century gothic",12)))
                self.line1.append(self.canva.create_line(500,((175+larg/2)-(esp*n))+(esp*i),600,((175+larg/2)-(esp*n))+(esp*i),fill="red"))
                self.line2.append(self.canva.create_line(300,225,500,((175+larg/2)-(esp*n))+(esp*i),fill="red"))

                
        else:
            n = int ((len(self.process) - 1) / 2)
            for i in range(0,len(self.process)):
                self.process_rect.append(self.canva.create_rectangle(600,(205-(esp*n))+(esp*i),700,((205+larg)-(esp*n))+(esp*i),fill="red"))
                self.label_process.append(self.canva.create_text(650,((205+larg/2)-(esp*n))+(esp*i),text=f"P{i+1}",font=("century gothic",12)))
                self.line1.append(self.canva.create_line(500,((205+larg/2)-(esp*n))+(esp*i),600,((205+larg/2)-(esp*n))+(esp*i),fill="red"))
                self.line2.append(self.canva.create_line(300,225,500,((205+larg/2)-(esp*n))+(esp*i),fill="red"))
                

    def draw_progress_bar(self):
        for i in range(len(self.process)):
            if ( i <= 8):
                #placer les poucentages a gauche
                self.label_bar.append(tkk.Label(self,text=f"P{i+1}",font=("century gothic",10)))
                self.label_bar[i].place(x=5,y=(530+20*i))
                self.pourcentage.append(tkk.Label(self,text='0%',font=("century gothic",10)))
                self.pourcentage[i].place(x=350,y=(530+20*i))
                self.progress_bar.append(tkk.Progressbar(self,orient="horizontal",length=300,mode="determinate"))
                self.progress_bar[i].place(x=50,y=(530+20*i))
            else:
                #continuer a droite
                self.label_bar.append(tkk.Label(self,text=f"P{i+1}",font=("century gothic",10)))
                self.label_bar[i].place(x=400,y=(530+20*(i-9)))
                self.pourcentage.append(tkk.Label(self,text='0%',font=("century gothic",10)))
                self.pourcentage[i].place(x=745,y=(530+20*(i-9)))
                self.progress_bar.append(tkk.Progressbar(self,orient="horizontal",length=300,mode="determinate"))
                self.progress_bar[i].place(x=445,y=(530+20*(i-9)))



        
    def update_time(self):
        # t s'incremente a chaque seconde
        self.t += 1
        self.label_t.configure(text=f"T = {self.t}")
        self.after(1000,self.update_time)
    
    def nouveau_process(self,key):
        #ce qui se produit quand une nouvelle duree est entree
        #validation duree
        d = self.entry_duree.get()
        if (not d ):#si aucune valeur n'est entree
            self.canva.itemconfig(self.indic_duree,fill = "#E62727")
        elif(d[0] == '-' or d[-1] =='-'):#si le format est incorrect
            self.canva.itemconfig(self.indic_duree,fill = "#E62727")   
        else:
            self.canva.delete("all")#effacer le caneva
            self.clear()#vider toutes les listes et reinitialiser les processus
            ajout_processus(d,self.t,file_attente=self.fileatt,process_list=self.process)#ajouter processus
            self.gantt,self.table = Round_Robin(self.fileatt,self.q)  #reexecuter le round robin
            self.timeline = slice_in_time_line(self.gantt) #recalculer les valeurs de temps
            self.finish_time = get_finish_time(self.table)#recalculer les temps de fin
            self.draw_widget()#redessiner les widgets
            self.canva.itemconfig(self.indic_duree,fill = "#2EEF38")
            globals.gantt = self.gantt
            globals.table = self.table
            
    
    def clear(self):
        '''Vider toutes les listes et reinitialiser tous les processus'''
        self.process_rect = []
        self.label_process = []
        self.line1  = []
        self.line2 = []
        self.label_bar = []
        self.progress_bar = []
        self.pourcentage = []
        for p in self.fileatt:
                p.restart()
    

    def light_up(self,i,color):
        '''colorier un prosessus donne'''
        self.canva.itemconfig(self.process_rect[i],fill=color)
        self.canva.itemconfig(self.line1[i],fill=color)
        self.canva.itemconfig(self.line2[i],fill=color)
        self.progress_bar[i].configure(style = f"{color}.Horizontal.TProgressbar")
        p = get_percentage(self.timeline,f"P{i+1}",self.t,self.fileatt)
        self.progress_bar[i]["value"] = p
        self.pourcentage[i].configure(text=f"{p}%")
    
    def animation(self):
        try:
            running = self.timeline[self.t][1]
            for p in self.fileatt:
                index = int(p.name[1:])-1
                #en cours
                if p.name == running:
                    self.light_up(index,"green")
                #termine
                elif (self.t >= self.finish_time[index]):
                    self.light_up(index,"gray")
                #en attente
                else:
                    self.light_up(index,"red")
        except IndexError :
            self.light_up(int(self.timeline[-1][1][1:])-1,"gray")
        self.after(1000,self.animation)

 

    
    



            
    
    
        


        
        


      
        
    