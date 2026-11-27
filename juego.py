import random

# Lista de caracteres especiales permitidos
PERMITIDOS = "¿¡?=)(/*+-%&$#!."

# 1. Excepción personalizada básica
class ContrasenaError(Exception):
    pass

# 2. Clase Contraseña
class Contrasena:
    def __init__(self, longitud):
        self.longitud = longitud
        self.valor = ""

    def generar(self):
        # Validar longitud mínima
        if self.longitud < 8:
            raise ContrasenaError("La longitud debe ser de al menos 8 caracteres.")
        
        mayusculas = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
        minusculas = "abcdefghijklmnopqrstuvwxyz"
        numeros = "0123456789"
        especiales = PERMITIDOS

        # Elegir obligatoriamente uno de cada tipo usando random.choice
        c1 = random.choice(mayusculas)
        c2 = random.choice(minusculas)
        c3 = random.choice(numeros)
        c4 = random.choice(especiales)
        
        # Guardarlos en una lista
        lista_pwd = [c1, c2, c3, c4]
        
        # Todos los caracteres disponibles para rellenar
        todos = mayusculas + minusculas + numeros + especiales
        
        # Rellenar el resto de la longitud sin repetir caracteres
        while len(lista_pwd) < self.longitud:
            caracter = random.choice(todos)
            if caracter not in lista_pwd:  # Evita que se repitan
                lista_pwd.append(caracter)
                
        # Mezclar la lista para que no queden en orden predecible
        random.shuffle(lista_pwd)
        
        # Unir todo para formar la contraseña en texto
        self.valor = "".join(lista_pwd)
        return self.valor

    def validar(self):
        # Validaciones paso a paso con bucles sencillos
        tiene_mayus = False
        tiene_minus = False
        tiene_num = False
        tiene_esp = False
        
        for letra in self.valor:
            if letra.isupper():
                tiene_mayus = True
            elif letra.islower():
                tiene_minus = True
            elif letra.isdigit():
                tiene_num = True
            elif letra in PERMITIDOS:
                tiene_esp = True
                
        # Comprobar si hay repetidos comparando la longitud con un conjunto (set)
        sin_repetir = len(self.valor) == len(set(self.valor))
        
        if not (tiene_mayus and tiene_minus and tiene_num and tiene_esp and sin_repetir):
            raise ContrasenaError("La contraseña no cumple con los requisitos necesarios.")
        
        return True

# 3. Clase Cofre
class Cofre:
    def __init__(self, es_valida):
        if es_valida:
            # Si es válida, elige un cofre positivo al azar
            tipos = ["Común", "Raro", "Legendario"]
            self.tipo = random.choice(tipos)
            
            if self.tipo == "Común":
                self.puntos = 10
            elif self.tipo == "Raro":
                self.puntos = 25
            else:
                self.puntos = 50
        else:
            # Si no es válida, abre un cofre maldito
            self.tipo = "Maldito"
            self.puntos = -20

# 4. Clase JuegoCazador (Administra los puntos y las rondas)
class JuegoCazador:
    def __init__(self):
        self.puntaje_total = 0

    def iniciar(self):
        print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
        print("      JUEGO: CAZADOR DE CONTRASEÑAS       ")
        print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
        
        while True:
            opcion = input("\n¿Deseas generar una contraseña? (si/no): ").lower()
            
            if opcion == 'si':
                print(f"\n¡Juego terminado! Tu puntaje acumulado es: {self.puntaje_total} puntos.")
                break
            elif opcion != 'no':
                print("Opción inválida. Escribe 's' para continuar o 'n' para salir.")
                continue
            
            try:
                # Pedir la longitud al usuario
                entrada = input("Ingresa la longitud de la contraseña (mínimo 8): ")
                
                # Verificar que sea un número
                if not entrada.isdigit():
                    raise ValueError("Debes ingresar un número entero válido.")
                
                longitud = int(entrada)
                
                # Crear y generar contraseña
                mi_pwd = Contrasena(longitud)
                password = mi_pwd.generar()
                
                # Validar contraseña
                mi_pwd.validar()
                
                # Abrir cofre positivo si todo salió bien
                cofre = Cofre(es_valida=True)
                self.puntaje_total += cofre.puntos
                
                print("\n---------------- RESULTADO ----------------")
                print(f"Contraseña generada : {password}")
                print(f"¡Abriste un cofre   : {cofre.tipo}!")
                print(f"Puntos obtenidos    : +{cofre.puntos}")
                print(f"Puntaje total       : {self.puntaje_total}")
                print("-------------------------------------------")
                
            except (ContrasenaError, ValueError) as error:
                # Si ocurre un error de longitud o validación, se abre cofre maldito
                print(f"\n[ALERTA]: {error}")
                cofre_maldito = Cofre(es_valida=False)
                self.puntaje_total += cofre_maldito.puntos
                print(f"¡Has abierto un cofre Maldito! Perdiste {abs(cofre_maldito.puntos)} puntos.")
                print(f"Puntaje total actual: {self.puntaje_total}")

# --- Ejecución del Programa ---
if __name__ == "__main__":
    juego = JuegoCazador()
    juego.iniciar()