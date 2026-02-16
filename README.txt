Tu vas programmer un Pong jouable dans le terminal avec des caractères
ASCII.
Deux raquettes se déplacent de haut en bas et une balle rebondit.
Quand la balle sort à gauche, le joueur de droite marque un point (et
inversement).
La partie s’arrête quand un joueur atteint le score de victoire.
Tout le jeu est codé en POO avec une boucle de jeu et un rendu ASCII.

Structure de dossiers recommandée
pong_ascii/
├─ game.py
├─ models.py
├─ render.py
└─ tests/
    ├─ test_etape1.py
    ├─ test_etape2.py
    ├─ test_etape3.py
    ├─ test_etape4.py
    ├─ test_etape5.py
    ├─ test_etape6.py
    ├─ test_etape7.py
    └─ test_etape8.py

Liste des étapes

Étape 1 : créer la classe Vec2 (positions/vitesses)

Étape 2 : créer la classe Paddle (raquette)

Étape 3 : créer la classe Ball (balle)

Étape 4 : créer la classe World (terrain + règles)

Étape 5 : créer render.py (affichage ASCII)

Étape 6 : collisions balle / murs haut-bas + rebond

Étape 7 : collisions balle / raquettes + rebond

Étape 8 : boucle de jeu jouable (game.py) + score + victoire

Important : les tests utilisent uniquement assert.
Ils sont déterministes et doivent passer sans entrée clavier.

Étape 1 — Vec2 (position et vitesse)
But de l’étape

Avoir un objet simple pour stocker des coordonnées (x, y) et faire
quelques opérations.

Classes attendues
Vec2

Rôle : représenter un point ou une vitesse en 2D.

Attributs : x: int, y: int

Méthodes :

copy() → renvoie une copie

add(other) → additionne (modifie l’objet) et renvoie self

À coder

Dans models.py : la classe Vec2.

Attendu

À la fin, on peut créer des positions et les additionner.

Fichiers concernés

models.py

tests/test_etape1.py

Tests (copier-coller)
# tests/test_etape1.py
from models import Vec2

def main():
     p = Vec2(3, 4)
     assert p.x == 3 and p.y == 4

     q = p.copy()
     assert q is not p
     assert (q.x, q.y) == (3, 4)

     v = Vec2(-1, 2)
     p.add(v)
     assert (p.x, p.y) == (2, 6)

     print("OK étape 1")

if __name__ == "__main__":
     main()


Commande :

python tests/test_etape1.py

Étape 2 — Paddle (raquette)
But de l’étape

Créer une raquette avec une position, une taille, et des déplacements
contrôlés.

Classes attendues
Paddle

Rôle : représenter une raquette verticale.

Attributs :

x: int (colonne fixe)

y: int (position du haut de la raquette)

height: int

Méthodes :

move(dy, min_y, max_y) : déplace verticalement puis bloque dans les
limites

cells() : renvoie la liste des cases occupées [(x,y), ...]

À coder

Dans models.py : la classe Paddle.

Attendu

La raquette ne sort jamais du terrain, et on peut connaître ses cases.

Fichiers concernés

models.py

tests/test_etape2.py

Tests
# tests/test_etape2.py
from models import Paddle

def main():
     p = Paddle(x=2, y=3, height=4)
     assert p.cells() == [(2,3),(2,4),(2,5),(2,6)]

     # limites : min_y=0, max_y=9 (donc y max pour le haut =
9-(height-1)=6)
     p.move(-10, min_y=0, max_y=9)
     assert p.y == 0

     p.move(+100, min_y=0, max_y=9)
     assert p.y == 6

     p.move(-1, min_y=0, max_y=9)
     assert p.y == 5

     print("OK étape 2")

if __name__ == "__main__":
     main()


Commande :

python tests/test_etape2.py

Étape 3 — Ball (balle)
But de l’étape

Créer une balle avec position et vitesse, et savoir l’avancer.

Classes attendues
Ball

Rôle : représenter la balle.

Attributs :

pos: Vec2

vel: Vec2

Méthodes :

step() : pos = pos + vel

reset(x, y, vx, vy) : remet position et vitesse

À coder

Dans models.py : la classe Ball.

Attendu

La balle avance correctement et peut être remise au centre.

Fichiers concernés

models.py

tests/test_etape3.py

Tests
# tests/test_etape3.py
from models import Vec2, Ball

def main():
     b = Ball(pos=Vec2(5, 5), vel=Vec2(1, -1))
     b.step()
     assert (b.pos.x, b.pos.y) == (6, 4)

     b.reset(x=10, y=3, vx=-2, vy=0)
     assert (b.pos.x, b.pos.y) == (10, 3)
     assert (b.vel.x, b.vel.y) == (-2, 0)

     print("OK étape 3")

if __name__ == "__main__":
     main()


Commande :

python tests/test_etape3.py

Étape 4 — World (terrain + score)
But de l’étape

Rassembler tout : dimensions, raquettes, balle, score, et règles
simples.

Classes attendues
World

Rôle : contenir l’état complet du jeu.

Attributs :

width, height

left: Paddle, right: Paddle

ball: Ball

score_left, score_right

Méthodes :

inside_y(y) : vrai si 0 ≤ y < height

point_scored() :

si ball.pos.x < 0 → point pour droite

si ball.pos.x >= width → point pour gauche

renvoie "LEFT", "RIGHT" ou None

À coder

Dans models.py : la classe World.

Attendu

On détecte correctement quand un point est marqué.

Fichiers concernés

models.py

tests/test_etape4.py

Tests
# tests/test_etape4.py
from models import Vec2, Paddle, Ball, World

def main():
     w = World(
         width=20, height=10,
         left=Paddle(x=1, y=3, height=3),
         right=Paddle(x=18, y=3, height=3),
         ball=Ball(pos=Vec2(5,5), vel=Vec2(1,0))
     )
     assert w.inside_y(0) is True
     assert w.inside_y(9) is True
     assert w.inside_y(10) is False

     w.ball.pos.x = -1
     assert w.point_scored() == "RIGHT"

     w.ball.pos.x = 20
     assert w.point_scored() == "LEFT"

     w.ball.pos.x = 10
     assert w.point_scored() is None

     print("OK étape 4")

if __name__ == "__main__":
     main()


Commande :

python tests/test_etape4.py

Étape 5 — Rendu ASCII (render.py)
But de l’étape

Fabriquer une fonction qui transforme l’état du monde en texte
affichable.

Classes / fonctions attendues

Dans render.py :

render(world) -> str

renvoie une chaîne contenant height lignes

chaque ligne a width caractères

bordures simples :

murs haut/bas en -

murs gauche/droite en |

raquettes en #

balle en O

vide en espace " "

Attendu

Le rendu a la bonne taille et contient bien les caractères.

Fichiers concernés

render.py

tests/test_etape5.py

Tests
# tests/test_etape5.py
from models import Vec2, Paddle, Ball, World
from render import render

def main():
     w = World(
         width=12, height=6,
         left=Paddle(x=1, y=2, height=2),
         right=Paddle(x=10, y=1, height=3),
         ball=Ball(pos=Vec2(5,3), vel=Vec2(1,0))
     )
     s = render(w)
     lines = s.splitlines()
     assert len(lines) == 6
     assert all(len(line) == 12 for line in lines)

     # murs
     assert set(lines[0]) <= set("-| O#")
     assert lines[0].count("-") >= 8
     assert lines[0][0] == "|" and lines[0][-1] == "|"

     # balle
     assert "O" in s

     # raquettes
     assert "#" in s

     print("OK étape 5")

if __name__ == "__main__":
     main()


Commande :

python tests/test_etape5.py

Étape 6 — Rebond sur murs haut/bas
But de l’étape

Quand la balle touche le haut ou le bas, elle rebondit (inverse vy).

À coder

Dans World (models.py) :

méthode bounce_on_walls()

si ball.pos.y <= 0 et ball.vel.y < 0 → ball.vel.y *= -1

si ball.pos.y >= height-1 et ball.vel.y > 0 → ball.vel.y *= -1

Attendu

La vitesse verticale s’inverse au bon moment.

Fichiers concernés

models.py

tests/test_etape6.py

Tests
# tests/test_etape6.py
from models import Vec2, Paddle, Ball, World

def main():
     w = World(
         width=20, height=10,
         left=Paddle(x=1, y=3, height=3),
         right=Paddle(x=18, y=3, height=3),
         ball=Ball(pos=Vec2(10,0), vel=Vec2(1,-1))
     )
     w.bounce_on_walls()
     assert w.ball.vel.y == 1  # rebond haut

     w.ball.pos.y = 9
     w.ball.vel.y = 1
     w.bounce_on_walls()
     assert w.ball.vel.y == -1  # rebond bas

     # pas de rebond si on s'éloigne du mur
     w.ball.pos.y = 0
     w.ball.vel.y = 1
     w.bounce_on_walls()
     assert w.ball.vel.y == 1

     print("OK étape 6")

if __name__ == "__main__":
     main()


Commande :

python tests/test_etape6.py

Étape 7 — Rebond sur raquettes (collision)
But de l’étape

Quand la balle arrive sur une raquette, elle rebondit (inverse vx).

À coder

Dans World :

méthode bounce_on_paddles()

Collision gauche :

si la balle va vers la gauche (vx < 0)

et si ball.pos.x == left.x + 1

et si ball.pos.y est dans la hauteur de la raquette

alors vx *= -1

Collision droite :

si vx > 0

et si ball.pos.x == right.x - 1

et si ball.pos.y est sur la raquette

alors vx *= -1

On prend une règle simple “à une case de la raquette” pour éviter les
bugs.

Attendu

La balle rebondit sur raquette, mais pas si elle n’est pas alignée.

Fichiers concernés

models.py

tests/test_etape7.py

Tests
# tests/test_etape7.py
from models import Vec2, Paddle, Ball, World

def main():
     left = Paddle(x=1, y=3, height=3)     # occupe y=3,4,5
     right = Paddle(x=18, y=2, height=4)   # occupe y=2,3,4,5

     w = World(
         width=20, height=10,
         left=left, right=right,
         ball=Ball(pos=Vec2(2,4), vel=Vec2(-1,0))  # à gauche, aligné
     )
     w.bounce_on_paddles()
     assert w.ball.vel.x == 1

     # pas aligné => pas de rebond
     w.ball.pos = Vec2(2,1)
     w.ball.vel = Vec2(-1,0)
     w.bounce_on_paddles()
     assert w.ball.vel.x == -1

     # rebond sur droite
     w.ball.pos = Vec2(17,3)
     w.ball.vel = Vec2(1,0)
     w.bounce_on_paddles()
     assert w.ball.vel.x == -1

     print("OK étape 7")

if __name__ == "__main__":
     main()


Commande :

python tests/test_etape7.py

Étape 8 — Jeu jouable (game.py) + score + victoire
But de l’étape

Faire la boucle principale : lire le clavier, déplacer les raquettes,
avancer la balle, gérer score, afficher.

À coder
Dans models.py (World)

Ajoute :

tick() :

avancer la balle (ball.step())

bounce_on_walls()

bounce_on_paddles()

vérifier point_scored() et mettre à jour les scores

reset_ball(direction) :

remet la balle au centre

direction vaut "LEFT" ou "RIGHT" pour choisir vx

Dans game.py

crée un World standard (ex: 60x20)

boucle jusqu’à victoire (ex: 5 points)

contrôle clavier simple (tour par tour) :

Joueur gauche : w (haut), s (bas)

Joueur droite : o (haut), l (bas)

q quitte

à chaque tour :

lire une commande (input)

déplacer raquettes

faire world.tick()

afficher le rendu (print(render(world)))

afficher le score

Tour par tour = beaucoup plus simple et portable que du “temps réel”
sans curses.

Attendu

Les tests vérifient tick() et la mise à jour du score.

Le jeu se lance avec python game.py et est jouable au clavier.

Fichiers concernés

models.py

game.py

tests/test_etape8.py

Tests
# tests/test_etape8.py
from models import Vec2, Paddle, Ball, World

def main():
     w = World(
         width=10, height=6,
         left=Paddle(x=1, y=2, height=2),
         right=Paddle(x=8, y=2, height=2),
         ball=Ball(pos=Vec2(0,3), vel=Vec2(-1,0))
     )
     # La balle va sortir à gauche après tick => point pour RIGHT
     w.tick()
     assert w.score_right == 1
     assert w.score_left == 0
     # après un point, la balle doit être remise dans le terrain
     assert 0 <= w.ball.pos.x < w.width
     assert 0 <= w.ball.pos.y < w.height

     # point pour LEFT
     w.ball.pos = Vec2(9,3)
     w.ball.vel = Vec2(1,0)
     w.tick()
     assert w.score_left == 1

     print("OK étape 8")

if __name__ == "__main__":
     main()


Commande :

python tests/test_etape8.py

Aide : squelette minimal attendu (sans donner tout le code)

Tu peux dire à l’élève de commencer par ces signatures (à compléter) :

models.py : Vec2, Paddle, Ball, World

render.py : render(world)

game.py : création du monde + boucle + input

(Le but du projet est que l’élève écrive le code, donc tu fournis
surtout le cahier des charges + tests.)

Compétences travaillées (récap)

POO : classes, attributs, méthodes, composition (World contient Ball et
Paddle)

Algorithmique : déplacements, rebonds, gestion de limites, règles de
score

Représentation : grille ASCII, conversion état → texte

Qualité : tests assert, fonctions petites, comportement déterministe

3 idées d’extensions (faciles et motivantes)

IA simple : la raquette de droite suit la balle (avec une vitesse
limitée).

Angles de rebond : quand la balle touche le haut de la raquette, elle
repart plus vers le haut (modifier vy).

Mode “obstacles” : ajouter un mur vertical au milieu avec un trou, la
balle rebondit dessus.