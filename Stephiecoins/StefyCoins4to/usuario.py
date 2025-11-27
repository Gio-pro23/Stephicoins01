from beneficios import guardar_beneficio, obtener_beneficios
from tareas import trabajoPractico
from beneficios import beneficios, cambiarFecha, puntosExtra, tutorias ##prob cambiar
from mailAutomation import enviar_mail #este es para el mail, pq bn trae la funcion de enviar mail


class usuario():
    def __init__(self,id,nombre,apellido,password,correo,edad): #el constructor, osea lo q va a tener todo lo q sea usuario
        self.id = id
        self.nombre = nombre
        self.apellido = apellido
        self.password = password
        self.correo = correo
        self.edad = edad



################################################################

class profesor(usuario):
    def __init__(self,id,nombre,apellido,password,correo,edad,especialidad):
        super().__init__(id,nombre,apellido,password,correo,edad)
        self.especialidad = especialidad

#act 2
    def asignarTarea(self,estudiante,tarea):
        estudiante.tareas.append(tarea)
        ##osea q se agrega la tarea a la lista de tareas del estudiante

##ENVIAR MAIL AL ASIGNAR UNA TAREA
        if estudiante.correo != "": ############FIJARM ESTE EXACTAMENTE
            enviar_mail(
                self.correo,     #el mail del profe
                self.password,       #la contraseña del profe
                estudiante.correo,     #el mail del estudiante
                "Nueva tarea asignada",
                f"Hola {estudiante.nombre}, se te fue asignada la tarea: {tarea.descripcion}"
            )

######act 1) 
    def chequearEntrega(self,estudiante,tarea):
        for t in estudiante.tareas:
            #se recorre las tareas del estudiante para ver sie esta entregada
            if t == tarea: #y si al recorrerla encuentra la tarea aparece esto de abajo
                print(f"La tarea '{t.descripcion}' ha sido marcada como entregada: {t.entrega}")


 ###### esto seria para que el profesor apruebe la tarea, por ahora si esta desaprobado simplemente no se corrige (o se pone nada)           
    def aprobarTarea(self,estudiante,tarea):
        for t in estudiante.tareas: #recorre (t)a lista de LAS tareas del estudiante
            if t == tarea:  #si la tarea es la misma q la q se quiere aprobar
                estudiante.coins=tarea.valor #se le suman los coins al estudiante
                t.aprobado=True
                print(f"{estudiante.nombre} ahora tiene {estudiante.coins} monedas.")

####MAIL######
        if estudiante.correo != "":   ##el != es distinto, osea si el correo del estudiante no esta vacio se enviaria el mail
            enviar_mail(
                self.correo,
                self.password,
                estudiante.correo,
                "Tarea aprobada",
                f"Felicitaciones {estudiante.nombre}, aprobaste la tarea :){tarea.descripcion}!" #lo q aparece si el mail se envia
            )

######para ver el beneficio del estudiante
#act 4
    def verBeneficiosEstudiante(self,estudiante):
        #se supone que se puede obtener los beneficios guardados de los estudiantes segun su ID
        beneficios = obtener_beneficios(estudiante.id)
        print(f"Beneficios de {estudiante.nombre}: {beneficios}") #y ese seria para que se impriman

#######################################################
#y ahi ya termina todo lo del profesor y sigue lo del estudiante, que hereda todo lo del usuario

#######################################################
class estudiante(usuario):
    def __init__(self,id,nombre,apellido,password,correo,edad,curso,legajo,coins=0):
        super().__init__(id,nombre,apellido,password,correo,edad)
        self.curso = curso
        self.legajo = legajo
        self.coins = coins
        self.tareas = [] #es una lista vacia pero donde se van a ir guardando las tareas que se asigenen
    


    #########################sus funciones
    def checkearTareas(self):
        for t in self.tareas:
            print(f"Tarea: {t.descripcion}, Entregada: {t.entrega}, Aprobada: {t.aprobado}")
#muestra todas las tareas y su estadp, es como un listado para q el estudainte vea, como l CIDI

    def entregarTarea(self,tarea):#este seria para marcar una tarea como entregada
        for t in self.tareas: #recorre la lista de tareas del estudiante y si la encuentra entonces la marca como entregada
            if t == tarea:
                t.entrega = True 
######


#######act 3, lo del beneficio y que le avise al profesor
    def canjearBeneficio(self,beneficio): #este es para comprar los beneficios si t alcanza
        if self.coins >= beneficio.costo: #si tiene mas o igual coins q el costo del beneficio
            self.coins -= beneficio.costo #o menos de lo q necesita
            guardar_beneficio(self.id, beneficio) #registra el beneficio comprado por el estudainte y si no hay lista la crea y agrega el beneficio

            enviar_mail(  ##esto se supone que notifica al profesor q un estudiante compro un beneficio
                profesor.correo,
                profesor.password,
                profesor.correo,
                "Un estudiante compró un beneficio",
                f"El estudiante {self.nombre} compró: {beneficio.nombre}"
            )
            print(f"Compraste el beneficio: {beneficio.nombre}")
        else:
            print("No tenés monedas suficientes.")


###########################################################