import random #Aletoriedad

# Lista de caracteres especiales permitidos
PERMITIDOS = "¿¡?=)(/*+-%&$#!."

# Excepción personalizada básica
class ContrasenaError(Exception):
    pass

# Clase Contraseña
class Contrasena:
    def __init__(self, longitud): #Constructor
        self.longitud = longitud
        self.valor = "" #Cadena vacia

    def generar(self):
        # Validar longitud mínima, si es menor a 8 lanza un mensaje
        if self.longitud < 8:
            raise ContrasenaError("La longitud debe ser de al menos 8 caracteres.")
    
        #Conjunto de minusculas, mayusculas, numeros y especiales (que es la misma lista del inicio)
        mayusculas = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
        minusculas = "abcdefghijklmnopqrstuvwxyz"
        numeros = "0123456789"
        especiales = PERMITIDOS

        #Elegir obligatoriamente uno de cada tipo usando random.choice
        c1 = random.choice(mayusculas)
        c2 = random.choice(minusculas)
        c3 = random.choice(numeros)
        c4 = random.choice(especiales)
        
        #Guardarlos en una lista
        lista_pwd = [c1, c2, c3, c4]
        #Crea todos sumando los cuatro grupos de caracteres. 
        todos = mayusculas + minusculas + numeros + especiales
        #Con un bucle while, elige caracteres al azar y
        #los agrega a lista_pwd solo si no están ya en la lista, hasta alcanzar self.longitud
        
        while len(lista_pwd) < self.longitud:
            caracter = random.choice(todos)
            if caracter not in lista_pwd:  # Evita que se repitan
                lista_pwd.append(caracter)
                
        # Mezclar la lista para que no queden en orden predecible
        random.shuffle(lista_pwd)
        
        # Unir todo para formar la contraseña en texto 
        self.valor = "".join(lista_pwd) #Convierte la lista en un solo string.
        return self.valor #Retorna la cadena 

    def validar(self):
        """Recorre cada carácter de self.valor con un bucle for y activa banderas(True) 
        si encuentra mayúscula, minúscula, dígito o carácter de PERMITIDOS."""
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
        """Revisa que no haya repetidos comparando len(self.valor) con len(set(self.valor)) (un set elimina duplicados"""    
        sin_repetir = len(self.valor) == len(set(self.valor))
        #Si falta algún tipo de carácter o hay repetidos, lanza ContrasenaError. Si todo está bien, devuelve True.
        if not (tiene_mayus and tiene_minus and tiene_num and tiene_esp and sin_repetir):
            raise ContrasenaError("La contraseña no cumple con los requisitos necesarios.")
        
        return True

#Clase Cofre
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

#Clase JuegoCazador (Administra los puntos y las rondas)
class JuegoCazador:
    def __init__(self):
        self.puntaje_total = 0

    def iniciar(self): #Ejecuta un bucle infinito (while True) por rondas:
        print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
        print("      JUEGO: CAZADOR DE CONTRASEÑAS       ")
        print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
        
        while True:
            #Pide al usuario si desea generar una contraseña y convierte la respuesta a minúsculas con .lower().
            opcion = input("\n¿Deseas generar una contraseña? (si/no): ").lower()
            
            if opcion == 'no':
                print(f"\n¡Juego terminado! Tu puntaje acumulado es: {self.puntaje_total} puntos.")
                break
            elif opcion != 'si':
                print("Opción inválida. Escribe 'si' para continuar o 'no' para salir.")
                continue
            
            try:
                # Pedir la longitud al usuario
                entrada = input("Ingresa la longitud de la contraseña (mínimo 8): ")
                """Verifica con .isdigit() que la longitud ingresada sea un número entero positivo antes de 
                convertirla con int(entrada)."""
                
                if not entrada.isdigit():
                    raise ValueError("Debes ingresar un número entero válido.")
                
                longitud = int(entrada)
                
                #Crear y generar contraseña, creando un objeto
                mi_pwd = Contrasena(longitud)
                password = mi_pwd.generar()
                
                # Validar contraseña
                mi_pwd.validar()
                """Si no hay errores, crea Cofre(es_valida=True), suma cofre.puntos a self.puntaje_total y 
                muestra el resumen de la ronda."""
                
                cofre = Cofre(es_valida=True)
                self.puntaje_total += cofre.puntos
                
                print("\n=========== RESULTADO==============")
                print(f"Contraseña generada : {password}")
                print(f"¡Abriste un cofre   : {cofre.tipo}!")
                print(f"Puntos obtenidos    : +{cofre.puntos}")
                print(f"Puntaje total       : {self.puntaje_total}")
                print("====================================")
                
            except (ContrasenaError, ValueError) as error:
                # Si ocurre un error de longitud o validación, se abre cofre maldito
                print(f"\n[ALERTA]: {error}")
                cofre_maldito = Cofre(es_valida=False)
                self.puntaje_total += cofre_maldito.puntos
                print(f"¡Has abierto un cofre Maldito! Perdiste {abs(cofre_maldito.puntos)} puntos.")
                print(f"Puntaje total actual: {self.puntaje_total}")

#Ejecución del Programa
if __name__ == "__main__":
    juego = JuegoCazador()
    juego.iniciar()