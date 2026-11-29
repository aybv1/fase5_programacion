import random #Aletoriedad

# Lista de caracteres especiales permitidos
PERMITIDOS = "¿¡?=)(/*+-%&$#!."

# Excepción personalizada básica
class ContrasenaError(Exception):
    pass

# Clase Contraseña
class Contrasena:
    def __init__(self, longitud): #Constructor
        self.__longitud = longitud
        self.__valor = "" #Cadena vacia

    @property
    def longitud(self):
        return self.__longitud

    @property
    def valor(self):
        return self.__valor

    def generar(self):
        # Validar longitud mínima, si es menor a 8 lanza un mensaje
        if self.__longitud < 8:
            raise ContrasenaError("La longitud debe ser de al menos 8 caracteres.")
    
        #Conjunto de minusculas, mayusculas, numeros y especiales (que es la misma lista del inicio)
        mayusculas = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
        minusculas = "abcdefghijklmnopqrstuvwxyz"
        numeros = "0123456789"
        especiales = PERMITIDOS

        #Crea todos sumando los cuatro grupos de caracteres. 
        todos = mayusculas + minusculas + numeros + especiales

        # Validar longitud máxima según los caracteres únicos disponibles
        max_permitido = len(set(todos))
        if self.__longitud > max_permitido:
            ContrasenaError(f"La longitud máxima permitida sin repetir es de {max_permitido} caracteres.")

        #Elegir obligatoriamente uno de cada tipo usando random.choice
        c1 = random.choice(mayusculas)
        c2 = random.choice(minusculas)
        c3 = random.choice(numeros)
        c4 = random.choice(especiales)
        
        #Guardarlos en una lista
        lista_pwd = [c1, c2, c3, c4]
        #Con un bucle while, elige caracteres al azar y
        #los agrega a lista_pwd solo si no están ya en la lista, hasta alcanzar self.__longitud
        
        while len(lista_pwd) < self.__longitud:
            caracter = random.choice(todos)
            if caracter not in lista_pwd:  # Evita q1ue se repitan
                lista_pwd.append(caracter)
                
        # Mezclar la lista para que no queden en orden predecible
        random.shuffle(lista_pwd)
        
        # Unir todo para formar la contraseña en texto 
        self.__valor = "".join(lista_pwd) #Convierte la lista en un solo string.
        return self.__valor #Retorna la cadena 

    def validar(self):
        """Recorre cada carácter de self.__valor con un bucle for y activa banderas(True) 
        si encuentra mayúscula, minúscula, dígito o carácter de PERMITIDOS."""
        tiene_mayus = False
        tiene_minus = False
        tiene_num = False
        tiene_esp = False
        
        for letra in self.__valor:
            if letra.isupper():
                tiene_mayus = True
            elif letra.islower():
                tiene_minus = True
            elif letra.isdigit():
                tiene_num = True
            elif letra in PERMITIDOS:
                tiene_esp = True
        """Revisa que no haya repetidos comparando len(self.__valor) con len(set(self.__valor)) (un set elimina duplicados"""    
        sin_repetir = len(self.__valor) == len(set(self.__valor))
        #Si falta algún tipo de carácter o hay repetidos, lanza ContrasenaError. Si todo está bien, devuelve True.
        if not (tiene_mayus and tiene_minus and tiene_num and tiene_esp and sin_repetir):
            raise ContrasenaError("La contraseña no cumple con los requisitos necesarios.")
        
        return True

#Clase Cofre (Clase base)
class Cofre:
    def __init__(self, tipo, puntos):
        self.__tipo = tipo
        self.__puntos = puntos

    @property
    def tipo(self):
        return self.__tipo

    @property
    def puntos(self):
        return self.__puntos

    def aplicar_puntos(self, puntaje_actual):
        return puntaje_actual + self.__puntos

#Clase hija: Cofre positivo
class CofrePositivo(Cofre):
    def __init__(self):
        # Elige un cofre positivo al azar
        tipos = ["Común", "Raro", "Legendario"]
        tipo_elegido = random.choice(tipos)
        
        if tipo_elegido == "Común":
            puntos = 10
        elif tipo_elegido == "Raro":
            puntos = 25
        else:
            puntos = 50
        super().__init__(tipo_elegido, puntos)

#Clase hija: Cofre maldito
class CofreMaldito(Cofre):
    def __init__(self):
        # Abre un cofre maldito
        super().__init__("Maldito", -20)

#Clase JuegoCazador (Administra los puntos y las rondas)
class JuegoCazador:
    def __init__(self):
        self.__puntaje_total = 0

    @property
    def puntaje_total(self):
        return self.__puntaje_total

    def iniciar(self): #Ejecuta un bucle infinito (while True) por rondas:
        print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
        print("      JUEGO: CAZADOR DE CONTRASEÑAS       ")
        print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
        
        while True:
            #Pide al usuario si desea generar una contraseña y convierte la respuesta a minúsculas con .lower().
            opcion = input("\n¿Deseas generar una contraseña? (si/no): ").strip().lower()
            
            if opcion == 'no':
                print(f"\n¡Juego terminado! Tu puntaje acumulado es: {self.__puntaje_total} puntos.")
                break2
            elif opcion != 'si':
                print("Opción inválida. Escribe 'si' para continuar o 'no' para salir.")
                continue
            
            try:
                # Pedir la longitud al usuario
                entrada = input("Ingresa la longitud de la contraseña (mínimo 8): ").strip()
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
                """Si no hay errores, crea CofrePositivo(), suma cofre.puntos a self.__puntaje_total y 
                muestra el resumen de la ronda."""
                
                cofre = CofrePositivo()
                self.__puntaje_total = cofre.aplicar_puntos(self.__puntaje_total)
                
                print("\n=========== RESULTADO==============")
                print(f"Contraseña generada : {password}")
                print(f"¡Abriste un cofre   : {cofre.tipo}!")
                print(f"Puntos obtenidos    : +{cofre.puntos}")
                print(f"Puntaje total       : {self.__puntaje_total}")
                print("====================================")
                
            except (ContrasenaError, ValueError) as error:
                # Si ocurre un error de longitud o validación, se abre cofre maldito
                print(f"\n[ALERTA]: {error}")
                cofre_maldito = CofreMaldito()
                self.__puntaje_total = cofre_maldito.aplicar_puntos(self.__puntaje_total)
                print(f"¡Has abierto un cofre Maldito! Perdiste {abs(cofre_maldito.puntos)} puntos.")
                print(f"Puntaje total actual: {self.__puntaje_total}")

#Ejecución del Programa
if __name__ == "__main__":
    juego = JuegoCazador()
    juego.iniciar()