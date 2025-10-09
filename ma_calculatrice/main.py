

# importation du module de gestion des interfaces graphique python
import tkinter as tk 
from tkinter import messagebox
import utils


# Constante de configuration pour le nom du fichier
LOGO_FILE = 'calculatrice.png'
BACK_SPACEIMAGE='delete.png'


#Création de la fenêtre d'interface 
root=tk.Tk()

#Titre de la fenêtre
root.title("Ma Calculatrice")

#Variable observable du widget Entry
for_eval=tk.StringVar() 
#Observateur
def leg_expression(btn):
    inter=for_eval.get()
    inter=inter + btn.cget('text')
    for_eval.set(inter)
    position=calcul.index(tk.INSERT)
    calcul.icursor(position+1)


#Dimensionnement de la fenêtre
root.geometry("350x500")

#Empêcher le redimensionnement de la fenêtre
root.resizable(False,False)

# Combinez le chemin du répertoire avec le chemin de l'image
image_path = utils.obtenir_chemin_logo(LOGO_FILE)
print(image_path)
image_backs=utils.obtenir_chemin_logo(BACK_SPACEIMAGE)
print(image_backs)


try : 
    app_icon=tk.PhotoImage(file=image_path)
    root.tk.call('wm', 'iconphoto', root._w, app_icon)

except tk.TclError :
    print("Le fichier image du logo est introuvable ou n'est pas dans le format approprier PNG/GIF.")

#Frame come toile

toile=tk.Frame(width=350,height=500, bg="#463637")
toile.pack()

#Zone de saisit des opérations avec un alignement à droite (propriété justify)

calcul=tk.Entry(root, textvariable=for_eval, font=('Digital-7',35,'bold'),bg="#94a05e")
calcul.place(relx=0.5,rely=0.09,height=60,width=300,anchor="n")

#On donne le focus à notre zone de saisie, le curseur qu y clignote.
calcul.focus_set() 

#Label pour la marque 
version =tk.Label(root, text="MMB Cal20-9", bg="#463637", fg="#FFFFFF")
version.place(relx=0.5, rely=0.28, anchor="center")

# Focntion d'évaluation des expression
def evaluation(*args):
    try :
        ex=for_eval.get()
        liste_re=utils.extraction(ex)
        print(liste_re)

            # L'opérateur que l'on recherche
        operateur = '*' 
        while operateur in liste_re:
            i = liste_re.index(operateur) 
            val_rep = "".join(liste_re[i-1 : i+2]) 
            result_rep = eval(val_rep)
            liste_re[i-1 : i+2] = [str(result_rep)]

        operateur = '/' 
        while operateur in liste_re:
            i = liste_re.index(operateur) 
            val_rep = "".join(liste_re[i-1 : i+2]) 
            result_rep = eval(val_rep)
            liste_re[i-1 : i+2] = [str(result_rep)]

        operateur = '+' 
        while operateur in liste_re:
            i = liste_re.index(operateur) 
            val_rep = "".join(liste_re[i-1 : i+2]) 
            result_rep = eval(val_rep)
            liste_re[i-1 : i+2] = [str(result_rep)]

        operateur = '-' 
        while operateur in liste_re:
            i = liste_re.index(operateur) 
            val_rep = "".join(liste_re[i-1 : i+2]) 
            result_rep = eval(val_rep)
            liste_re[i-1 : i+2] = [str(result_rep)]

        for_eval.set(liste_re[0])
    except ZeroDivisionError:
        print("Erreur : division par zéro interdite !")
        messagebox.showerror("Division par Zéro", "Division par zéro interdite !")

    except :
        print('----L\'expression à évaluer est incorrecte ----')
        messagebox.showerror("Alerte", "L\'expression à évaluer est incorrecte")

# Fonction des vérification des saisie, les étiquettes de la calculatrices sont les seules autorisés  
def verification_saisie(*args):
    autorized_charact=['0','1','2','3','4','5','6','7','8','9','+','-','.','×','÷','(',')']
    contenu=for_eval.get()
    try:
        last_charact=contenu[-1]
        #print(last_charact)
        if (contenu != "") and (last_charact not in autorized_charact):
            nouveau_contenu=contenu[:-1]
            for_eval.set(nouveau_contenu)
    except :
        print('------- La zone de saisie est vide ---------')

for_eval.trace_add('write', verification_saisie)

#Nettoyage complet de la zone de saisie

def clean_all(vo):
    vo.set("")

# Backspace

def backspace():
    content=for_eval.get()
    new_contenu=content[:-1]
    for_eval.set(new_contenu)

#Bouton ligne 1

btn7=tk.Button(root, text='7', font=('Times New Roman', 20, 'bold'),  highlightbackground="#463637", width=3, bg="#816162",fg="#FFFFFF")
btn7.config(command=lambda: leg_expression(btn7)) 
btn7.place(relx=0.04,rely=0.35)

btn8=tk.Button(root, text='8', font=('Times New Roman', 20, 'bold'), highlightbackground="#463637", width=3, bg="#816162",fg="#FFFFFF")
btn8.config(command=lambda: leg_expression(btn8)) 
btn8.place(relx=0.28,rely=0.35)

btn9=tk.Button(root, text='9', font=('Times New Roman', 20, 'bold'),  highlightbackground="#463637", width=3, bg="#816162",fg="#FFFFFF")
btn9.config(command=lambda: leg_expression(btn9)) 
btn9.place(relx=0.52,rely=0.35)

btn_moins=tk.Button(root, text='-', font=('Times New Roman', 20, 'bold'), highlightbackground="#463637", width=3, bg="#e7870c",fg="#FFFFFF")
btn_moins.config(command=lambda: leg_expression(btn_moins)) 
btn_moins.place(relx=0.76,rely=0.35)

#Bouton linge 2

btn4=tk.Button(root, text='4', font=('Times New Roman', 20, 'bold'), highlightbackground="#463637", width=3, bg="#816162",fg="#FFFFFF")
btn4.config(command=lambda: leg_expression(btn4)) 
btn4.place(relx=0.04,rely=0.47)

btn5=tk.Button(root, text='5', font=('Times New Roman', 20, 'bold'), highlightbackground="#463637", width=3, bg="#816162",fg="#FFFFFF")
btn5.config(command=lambda: leg_expression(btn5)) 
btn5.place(relx=0.28,rely=0.47)

btn6=tk.Button(root, text='6', font=('Times New Roman', 20, 'bold'), highlightbackground="#463637", width=3, bg="#816162",fg="#FFFFFF")
btn6.config(command=lambda: leg_expression(btn6)) 
btn6.place(relx=0.52,rely=0.47)

btn_plus=tk.Button(root, text='+', font=('Times New Roman', 20, 'bold'),highlightbackground="#463637",  width=3, bg="#e7870c",fg="#FFFFFF")
btn_plus.config(command=lambda: leg_expression(btn_plus)) 
btn_plus.place(relx=0.76,rely=0.47)

#bouton ligne 3

btn1=tk.Button(root, text='1', font=('Times New Roman', 20, 'bold'),highlightbackground="#463637",  width=3, bg="#816162",fg="#FFFFFF")
btn1.config(command=lambda: leg_expression(btn1)) 
btn1.place(relx=0.04,rely=0.59)

btn2=tk.Button(root, text='2', font=('Times New Roman', 20, 'bold'), highlightbackground="#463637", width=3, bg="#816162",fg="#FFFFFF")
btn2.config(command=lambda: leg_expression(btn2)) 
btn2.place(relx=0.28,rely=0.59)

btn3=tk.Button(root, text='3', font=('Times New Roman', 20, 'bold'), highlightbackground="#463637", width=3, bg="#816162",fg="#FFFFFF")
btn3.config(command=lambda: leg_expression(btn3)) 
btn3.place(relx=0.52,rely=0.59)

btn_div=tk.Button(root, text='÷', font=('Times New Roman', 20, 'bold'), highlightbackground="#463637",  width=3, bg="#e7870c",fg="#FFFFFF")
btn_div.config(command=lambda: leg_expression(btn_div)) 
btn_div.place(relx=0.76,rely=0.59)

#Boutons lignes 4

btn0=tk.Button(root, text='0', font=('Times New Roman', 20, 'bold'),  highlightbackground="#463637", width=3, bg="#816162",fg="#FFFFFF")
btn0.config(command=lambda: leg_expression(btn0)) 
btn0.place(relx=0.04,rely=0.71)

btn_point=tk.Button(root, text='.', font=('Times New Roman', 20, 'bold'), highlightbackground="#463637",  width=3, bg="#816162",fg="#FFFFFF")
btn_point.config(command=lambda: leg_expression(btn_point)) 
btn_point.place(relx=0.28,rely=0.71)

btn_egale=tk.Button(root, text='=', font=('Times New Roman', 20, 'bold'), command=evaluation, highlightbackground="#463637", width=3, bg="#3daf71",fg="#FFFFFF")
btn_egale.place(relx=0.52,rely=0.71)

btn_prod=tk.Button(root, text='×', font=('Times New Roman', 20, 'bold'), highlightbackground="#463637",  width=3, bg="#e7870c",fg="#FFFFFF")
btn_prod.config(command=lambda: leg_expression(btn_prod)) 
btn_prod.place(relx=0.76,rely=0.71)

#Boutons lignes 5

btnpg=tk.Button(root, text='(', font=('Times New Roman', 20, 'bold'),  highlightbackground="#463637", width=3, bg="#816162",fg="#FFFFFF")
btnpg.config(command=lambda: leg_expression(btnpg)) 
btnpg.place(relx=0.04,rely=0.82)

btnpd=tk.Button(root, text=')', font=('Times New Roman', 20, 'bold'), highlightbackground="#463637",  width=3, bg="#816162",fg="#FFFFFF")
btnpd.config(command=lambda: leg_expression(btnpd)) 
btnpd.place(relx=0.28,rely=0.82)


try : 
    back_icon=tk.PhotoImage(file=image_backs)
    btne=tk.Button(root, image=back_icon, font=('Times New Roman', 20, 'bold'),activebackground='#816162',highlightbackground="#463637", height=35, width=62, bg="#3daf71",fg="#FFFFFF")
    btne.config(command=lambda : backspace())
    btne.place(relx=0.52,rely=0.82)

except tk.TclError :
    print("Le fichier image du boutton est introuvable ou n'est pas dans le format approprier PNG/GIF.")
    btne=tk.Button(root, text='<-', font=('Times New Roman', 20, 'bold'), highlightbackground="#463637",  width=3, bg="#3daf71",fg="#FFFFFF")
    btne.config(command=lambda : backspace())
    btne.place(relx=0.52,rely=0.82)


btnca=tk.Button(root, text='AC', command=lambda:clean_all(for_eval), font=('Times New Roman', 20, 'bold'), highlightbackground="#463637",  width=3, bg="#e7870c",fg="#FFFFFF")
btnca.place(relx=0.76,rely=0.82)

#Label pour version de l'application
version =tk.Label(root, text="Version 0.1.0", bg="#463637", fg="#FFFFFF")
version.place(relx=0.5, rely=0.96, anchor="s")

#Démarrage du contrôleur d'événement
root.mainloop()


