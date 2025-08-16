
import os

class Servidor:
    def __init__(self):
        self.request_fifo = '/tmp/request_fifo_common'
        self.presupuesto = 0

        if not os.path.exists(self.request_fifo):
            os.mkfifo(self.request_fifo)

        print(f"[SERVIDOR] FIFO creado en {self.request_fifo}")
    
    def escuchar(self): #para escuchar y recibir los mensajes
        while True: #Abre el fifo en modo lectura "r"
            with open(self.request_fifo, 'r') as fifo:
                respuesta = fifo.readline()
                print(respuesta)
                
            partes = mensaje.split('|')  # Separa PID de lo demás
            pid = partes[0] #toma el pid
            accion_y_cantidad = partes[1] #toma la accion y cantidad

            accion, cantidad = accion_y_cantidad.split(':')  # Separa acción de cantidad
            cantidad = int(cantidad)

            print("PID:", pid)
            print("Acción:", accion)
            print("Cantidad:", cantidad)
        
            if accion == "update":
                self.presupuesto += cantidad
                respuesta = f"Presupuesto actualizado: {self.presupuesto}"
            elif accion == "query":
                respuesta = f"Presupuesto actual: {self.presupuesto}"
            else:
                respuesta = "Acción no reconocida."
        
            response_fifo = f"/tmp/response_fifo_{pid}"

            with open(response_fifo, 'w') as fifo_resp:
                fifo_resp.write(respuesta)
        

