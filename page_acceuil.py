
import tkinter as tk
import tkinter.ttk as tkk
import globals
class page_accueil(tk.Tk):
    def __init__(self):
        super().__init__()
        self.geometry("500x300")#taille de la fenetre
        self.title ("Round robin")#style
        self.style = tkk.Style()
        self.style.theme_use('vista')#theme
        self.resizable = (False,False)#non rediemsionnable
        #verification
        self.validate_value = self.register(self.verify_integer)
        self.validate_duree = self.register(self.verify_duree)
        self.label_error = tkk.Label(self,text="",font=("algerian",12),foreground="red")
        self.label_error.place(x=10,y=260)   
           
        #nombre processus
        self.label_processus = tkk.Label(self,text="Nombres de processus",font=("century gothic",12)).place(x=50,y=50)
        self.entry_processus = tkk.Entry(self,validate="key",validatecommand=(self.validate_value,"%P"))
        self.entry_processus.place(x=250,y=50,width=180)

        #duree
        self.label_duree = tkk.Label(self,text="Duree",font=("century gothic",12)).place(x=160,y=100)
        self.entry_duree = tkk.Entry(self,validate="key",validatecommand=(self.validate_duree,"%P"))
        self.entry_duree.place(x=250,y=100,width=180)

        

        #quantum
        self.label_quantum = tkk.Label(self,text="Quantum",font=("century gothic",12)).place(x=145,y=150)
        self.entry_quantum = tkk.Entry(self,validate="key",validatecommand=(self.validate_value,"%P"))
        self.entry_quantum.place(x=250,y=150,width=180)


        #lancer 
        self.button = tkk.Button(self,text="Lancer",width=12,command=self.lancer).place(x=200,y=220) 

    def verify_integer(self,value):
        return value.isdigit() or value =="" 
    
    def verify_duree(self,value:str):
        return value.isdigit() or value == "" or all((i.isdigit() or i=="") for i in value.split('-'))
    
    def lancer(self):
        n = self.entry_processus.get()
        d = self.entry_duree.get()
        q = self.entry_quantum.get()
        #si l'utilisateur n'a rien entre
        if (not n or not d or not q):
            self.label_error.configure(text="remplissez tous les champs") 
        #si le nombre de duree entre n'est pas valide
        elif(d.count('-') != int(n)-1):
            self.label_error.configure(text="Nombre de durees invalides") 
        #si tout est respecte passer les informations a la prochaine fenetre
        else:
            self.destroy()
            globals.simulation_data = [n,d,q]


    
    
 

        
        
        
