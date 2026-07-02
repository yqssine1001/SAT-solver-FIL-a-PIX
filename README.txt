Pour exécuter le programme, il suffit de lancer le ProjetFini.py
Ensuite il demandera un nom de fichier map (il faut préciser l'extension .txt), contenu dans le dossiers maps.
Puis une première fenêtre s'ouvre pour afficher la map non résolu.
Puis si vous appuyez sur la croix, une deuxième fenètre s'ouvrira pour afficher la map résolu.
(Et si vous appuyez sur la croix, vous pourrez toujours ouvrir le DIMACS dans Output.txt, mais pas la solution)

ATTENTION: Il faut installer (si besoin) la bibliothèque python-sat, pour le sat solveur.
	pip install python-sat


Le format des maps est:	-sur la première ligne, le nombre de colones
			-sur la première ligne, le nombre de lignes
			-puis la map, ligne par ligne, avec un . si la case n'a pas d'indice, et sinon un nombre pour l'indice
(Quelques maps ont déja été préparés par nos soins mais, ce format étant facilement faisable à la main, on peut aisément en ajouter des nouvelles)


Et s'il y a besoin de tester les parties indépendamment : -pour lire la carte on utilise la commande 'ma_carte = Carte("./chemin/jusqu/au/fichier/nom_du_fichier.txt")'
							  -pour afficher la carte on utilise la commande 'ma_carte.afficher_map()'
							  -pour afficher la solution on utilise la commande 'ma_carte.afficher_resultat()'
							  -pour créer la fnc correspondante à la carte on utilise la commande 'ma_carte.fnc()'							  -pour résoudre la carte on utilise la commande 'ma_carte.resoudre()'
(et les fnc peuvent être afficher de manière compréhensible dans un print)