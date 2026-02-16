from models import Paddle

def main():
     p = Paddle(x=2, y=3, height=4)
     assert p.cells() == [(2,3),(2,4),(2,5),(2,6)]

     # limites : min_y=0, max_y=9 (donc y max pour le haut = 9-(height-1)=6)
     p.move(-10, min_y=0, max_y=9)
     assert p.y == 0

     p.move(+100, min_y=0, max_y=9)
     assert p.y == 6

     p.move(-1, min_y=0, max_y=9)
     assert p.y == 5

     print("OK étape 2")

if __name__ == "__main__":
     main()