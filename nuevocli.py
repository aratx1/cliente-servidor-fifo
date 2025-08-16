import os

class Cliente:
    def __init__(self): # Obtener el PID del proceso y crear el FIFO de respuesta personalizado.
        self.pid = str(os.getpid()) #pide el id y lo transforma en string
        self.response_fifo = f'/tmp/response_fifo_{self.pid}' #fifo!! copiado del profesor
        
        if not os.path.exists(self.response_fifo): # si no existe 
            os.mkfifo(self.response_fifo) # si no existe el fifo, entonces lo crea  
            
        return print(f"fifo creado: {self.response_fifo}")
    
def enviar_solicitud(self, accion, cantidad=0):
    # Validar que la acción sea válida
    if accion not in ['sumar', 'restar', 'consultar']:
        print("Acción no válida.")
        return

    # condicional de las acciones
    if accion == 'consultar':
        accion_real = 'query'
        cantidad = 0  # No se necesita cantidad para consultar. correccion de print(cantidad)
    else:
        accion_real = 'update'
        if accion == 'restar':
            cantidad = -abs(cantidad)  # recibe un numero negativo
        else:
            cantidad = abs(cantidad)   # recibe un número positivo


    request_fifo = '/tmp/request_fifo_common' #linea copiada del profesor; definir el fifo comun del servidor
    mensaje = f"{self.pid}|{accion_real}:{cantidad}" #mensaje que le aparece al cliente

    # Enviar el mensaje, corección de print(mensaje)
    with open(request_fifo, 'w') as fifo:
        fifo.write(mensaje)
    
    #Recibe la respuesta  
    response_fifo = self.response_fifo #guarda la respuesta del servidor, corregido
    with open(response_fifo, 'r') as fifo:
        respuesta = fifo.readline()
        print(respuesta)
    

    print(f"[ENVIADO] {mensaje}")
     


        

        

    

    
    
    