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