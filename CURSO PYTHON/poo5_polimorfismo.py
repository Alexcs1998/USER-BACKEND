#POLOMORFISMO

class Arma:
    def __init__(self, balas, peso):
           self.balas = balas
           self.peso = peso

    def __repr__(self):
            return f"[balas: { self.balas }, \n" \
                   f"peso:   { self.peso }] \n \n"
    
    def disparar(self):
          print("El arma dispara")
    
class Pistola(Arma):
      
      def disparar(self):
            print("El arma dispara lento")

class Ametralladora(Arma):
      def disparar(self):
            print("El arma dispara rapido")
    
arma = Arma(15, 8)
arma.disparar()
pistola = Pistola(12, 15)
pistola.disparar()
ametralladora = Ametralladora(20, 10)
ametralladora.disparar()