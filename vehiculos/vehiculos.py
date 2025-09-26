class animal:
 def descripcion (self):
     return "soy un animal"
 def sonido (self):
     return "mi sonido es"


class perro (animal):
  def descripcion (self):
      return "soy un perro, un animal domestico fiel"

  def sonido(self):
      return "Guau Guau"

class gato (animal):
  def descripcion (self):
     return "soy un gato, un animal independiente y agil"
  
  def sonido(self):
      return "Miau Miau"
class perico(animal):
    def descripcion(self):
        return"soy un ave, un animal que puede volar"

    def sonido(self):
        return "poli quiere una galleta"
def main ():
    print("seleccione un animal")
    print("1. perro")
    print("2. gato")
    print("3.perico")

    opcion = input("Seleccione una opcion 1-3: ")
    print(f"\nLa opcion es: {opcion}")

    if opcion == "1":
        animal = perro()
    elif opcion == "2":
        animal = gato()
    elif opcion == "3":
        animal = perico()
    else:
        print("Opcion no valida.")
        return
    print("\n El Resultado es: ")
    print(animal.descripcion())
    print("Sonido:", animal.sonido())

   

if __name__ == "__main__":
    main()
