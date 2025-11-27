beneficios_guardados = {}

def guardar_beneficio(id_estudiante, beneficio):
    # Si el estudiante todavía no tiene beneficios q se hayan registrado se crea en el diccionario.
    
    if id_estudiante not in beneficios_guardados:#mira si el id del estudiante no esta en el diccionario
        beneficios_guardados[id_estudiante] = []  # # Se guarda solo el nombre del beneficio al estudiante
    beneficios_guardados[id_estudiante].append(beneficio) #y aca lo q hace es q se agrega el beneficio a la lista de beneficios del estudiante   


###############
def obtener_beneficios(id_estudiante):
    return beneficios_guardados.get(id_estudiante, []) #lo q hace esto es q busca los beneficios del estudiante, y si no tiene nada guardado etonces devuelve una lista vacia
#el get es de tomar, en este caso el valor de un diccionario, osea beneficios_guardados



#############################################################
# estos seriam las clases de los beneficios, osea primero un constructor de lo q va a tener todos los beneficios y dsp lo heredan con el self
class beneficios():
    def __init__(self, nombre, costo):
        self.nombre = nombre
        self.costo = costo
    

class cambiarFecha(beneficios):
    def __init__(self):
        nombre = "Cambiar fecha de entrega"
        costo = 50  
        super().__init__(nombre, costo)

class puntosExtra(beneficios):
    def __init__(self):
        nombre = "Puntos extra"
        costo = 30
        super().__init__(nombre, costo)

class tutorias(beneficios):
    def __init__(self):
        nombre = "Tutorías"
        costo = 40
        super().__init__(nombre, costo)
        ##################################################