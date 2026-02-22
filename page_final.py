
import matplotlib.pyplot as plt
def show_stat(g,t):
    '''dessine la table de gantt et le tableau de fin'''
    gantt = g
    processes = [i[0] for i in t]
    y_pos = {p:i for i,p in enumerate(processes)}

    #TABLE
    columns = ["Processus","Arrivee","Duree","Fin","Attente","Rotation"]
    table_data = t 
    
    #FIGURE
    fig,(ax_gantt,ax_table)= plt.subplots(2,1,figsize=(8,5),gridspec_kw = {"height_ratios":[2,1]})

    #GANTT
    for p,start,dur,color in gantt:
        ax_gantt.barh(y_pos[p],dur,left=start,color=color,edgecolor="black")
        ax_gantt.set_yticks(range(len(processes)))
        ax_gantt.set_yticklabels(processes)
        ax_gantt.set_xlabel("Temps")
        ax_gantt.set_title("Diagramme de gantt")
        ax_gantt.grid(axis="x",linestyle="--",alpha=0.5)
    #TABLE

    ax_table.axis("off")
    table = ax_table.table(cellText=table_data,colLabels=columns,loc="center",cellLoc="center")
    table.scale(1,1.5)
    plt.tight_layout()   
    plt.show()  
