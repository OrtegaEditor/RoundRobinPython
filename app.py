from core import *
from page_acceuil import page_accueil
from page_principal import page_principal
from page_final import show_stat
import globals
#lancer la page d'acceuil
a = page_accueil()
a.mainloop()
#lancer la page principala
b = page_principal()
b.mainloop()
#afficher les stats
show_stat(globals.gantt,globals.table)