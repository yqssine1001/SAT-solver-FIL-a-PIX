##Imports
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap
from copy import deepcopy
from pysat.formula import CNF
from pysat.solvers import Glucose3


##Classes
class Carte:
    def __init__(self, fichier):
        F=open(fichier,"r")
        self.nbcol=int(F.readline())
        self.nbli=int(F.readline())
        self.tab = []
        for _ in range(self.nbli):
            self.tab.append(self.__lire_ligne(F.readline()))
        self.resolu = False
        self.solution = None
        F.close()

    def __lire_ligne(self,ligne):  #fonction intermediaire pour l'init
        liste=[]
        for car in ligne:
            if car=='.':
                liste.append(10)
            elif car!='\n':
                liste.append(int(car))
        return liste

    def fnc(self):
        fnc_retour = Conjonction([])
        for i in range(self.nbli):
            for j in range(self.nbcol):
                fnc_case = generateur_fnc(i,j,self.tab[i][j],self.nbli,self.nbcol)
                if fnc_case != Conjonction([Disjonction([])]):
                    fnc_retour.extend(fnc_case)
        return fnc_retour

    def afficher_resultat(self):
        indices =np.array(self.tab)
        bombes =np.array(self.solution)
        cmap =ListedColormap(["black","white"])
        plt.figure(figsize=(bombes.shape[1]/2,bombes.shape[0]/2))
        plt.pcolormesh(bombes,cmap=cmap,edgecolors="gray",linewidth=1)
        plt.gca().invert_yaxis()
        for i in range(indices.shape[0]):
            for j in range(indices.shape[1]):
                if indices[i,j]!= 10:
                    plt.text(j+0.5,i+0.5,str(indices[i,j]),ha='center',va='center',color='green')
                else:
                    plt.text(j+0.5,i+0.5,"",ha='center',va='center',color='green')

        plt.axis("off")
        plt.show()

    def afficher_map(self):
        indices =np.array(self.tab)
        cmap =ListedColormap(["gray"])
        plt.figure(figsize=(indices.shape[1] / 2, indices.shape[0] / 2))
        plt.pcolormesh(indices, cmap=cmap, edgecolors="black", linewidth=1)
        for i in range(indices.shape[0]):
            for j in range(indices.shape[1]):
                if indices[i, j] != 10:
                    plt.text(j + 0.5, i + 0.5, str(indices[i, j]), ha='center', va='center', color='yellow')
                else:
                    plt.text(j + 0.5, i + 0.5, "", ha='center', va='center', color='yellow')
        plt.axis("off")
        plt.show()

    def resoudre(self):
        def dic_to_list(dic,xx,yy):
            lis=[]
            for y in range(yy):
                souslis=[]
                for x in range(xx):
                    key = str(y)+","+str(x)
                    souslis.append(dic[key])
                lis.append(souslis)
            return lis
        dimac_CNF(self.fnc(),"Output.txt", self.nbcol, self.nbli)
        cnf = CNF(from_file="Output.txt")
        solver = Glucose3()
        solver.append_formula(cnf)
        if solver.solve():
            self.resolu = True
            solution = solver.get_model()
            dic={}
            for emplacement in solution:
                cle=str((abs(emplacement)-1)//self.nbcol)+","+str((abs(emplacement)-1)%self.nbcol)
                dic[cle]=int(emplacement>0)
            self.solution = dic_to_list(dic, self.nbcol, self.nbli)
        else:
            print("Pas de solution, il y a un problème avec le test")
            exit(1)

class Literal:
    def __init__(self,v,s=True):
        self.variable = v         #str, le nom de la variable
        self.signe = s            #booléen, False s'il y a une négation devant

    def __eq__(self, l):
        return (type(l) == Literal and l.variable == self.variable and l.signe == self.signe)

    def __str__(self):
        if self.signe:
            return self.variable
        return '-'+self.variable

    def to_list(self):
        if self.signe:
            return self.variable
        return '-'+self.variable

    def copy(self):
        return Literal(self.variable,self.signe)

    def oppose(self):
        return Literal(self.variable, not self.signe)

class Conjonction:
    def __init__(self,tab=[]):
        self.liste = tab
        self.l = len(tab)

    def __eq__(self, c):
        return (type(c) == Conjonction and c.liste == self.liste and c.l == self.l)

    def __str__(self):
        return "(" + " ET ".join(str(elm) for elm in self.liste) + ")"

    def to_list(self):
        return [elm.to_list() for elm in self.liste]

    def copy(self):
        return Conjonction([elm.copy() for elm in self.liste])

    def append(self,elm):
        self.liste.append(elm)
        self.l += 1

    def extend(self,elm):
        if elm != None:
            self.liste.extend(elm.liste)
            self.l += elm.l

    def remove(self,elm):
        self.liste.remove(elm)
        self.l-=1

class Disjonction:
    def __init__(self,tab=[]):
        self.liste = tab
        self.l = len(tab)

    def __eq__(self, d):
        return (type(d) == Disjonction and d.liste == self.liste and d.l == self.l)

    def __str__(self):
        return "(" + " OU ".join(str(elm) for elm in self.liste) + ")"

    def to_list(self):
        return [elm.to_list() for elm in self.liste]

    def copy(self):
        return Disjonction([elm.copy() for elm in self.liste])

    def append(self,elm):
        self.liste.append(elm)
        self.l += 1

    def extend(self,elm):
        if elm != None:
            self.liste.extend(elm.liste)
            self.l += elm.l

    def remove(self,elm):
        self.liste.remove(elm)
        self.l-=1

##Fonctions auxilières
def copie_fnc(tab, newtab): #copy la première fnc dans la deuxième
    newtab.liste.clear()
    newtab.liste.extend(tab.copy().liste)

def generateur_fnc(i,j,n,x,y):
    cases = []
    for i0 in [i-1,i,i+1]:
        for j0 in [j-1,j,j+1]:
            if i0>=0 and i0<=x-1 and j0>=0 and j0<=y-1:
                cases.append(str(i0)+","+str(j0))
    len_cases=len(cases)
    rep = []
    #bombes >= n
    generateur_fnc_rec(rep,[],cases,len_cases,0,0,len_cases-n,True)
    #libres >= 9-n
    generateur_fnc_rec(rep,[],cases,len_cases,0,0,n,False)
    return Conjonction(rep)

def generateur_fnc_rec(rep,tmp,cases,len_cases,i_k,k,n,bombe):
    if k-n>=1:
        rep.append(Disjonction(tmp.copy()))
    else:
        for i in range(i_k+1,len_cases-n+k+1):
            if bombe:
                tmp.append(Literal(cases[i-1],False))
            else:
                tmp.append(Literal(cases[i-1],True))
            generateur_fnc_rec(rep,tmp,cases,len_cases,i,k+1,n,bombe)
            tmp.pop()

def dimac_CNF(FNC,Fname,nbcol,nbli):
    try:
        F=open(Fname,"w")
        F.write("c\n")
        F.write("c\n")
        F.write("c probleme FNC\n")
        F.write("c\n")
        F.write("c\n")
        F.write("p cnf"+" "+str(nbcol*nbli)+" "+str(FNC.l)+"\n")
        for clause in FNC.liste:
            ligne=""
            for variable in clause.liste:
                i, j = variable.variable.split(",")
                var_num = int(i) * nbcol + int(j) + 1
                if variable.signe:
                    ligne=ligne+ str(var_num)+" "
                else:
                    ligne=ligne+ "-"+str(var_num)+" "
            ligne=ligne+"0"
            F.write(ligne+"\n")
        F.close()
    except:
        print("Erreur à l'ouverture du fichier")


##Tests
if __name__=="__main__":
    Fname = input("Entrez le nom du fichier, avec l'extension (pensez à le mettre dans le dossier maps):\n")
    tmpC = Carte("./maps/"+Fname)
    print("\nAppuyez sur la croix (de la fenêtre qui vient de s'ouvrir) pour continuer.\n")
    tmpC.afficher_map()
    tmpC.resoudre()
    print("Appuyez sur la croix (de la fenêtre qui vient de s'ouvrir) pour terminer.\n")
    tmpC.afficher_resultat()
    print("Le fichier Output.txt contient le DIMACS (si besoin).")
