import grpc
import random
from concurrent import futures
import clima_pb2
import clima_pb2_grpc

class ClimaServicer(clima_pb2_grpc.ClimaServiceServicer):
    def GetClima(self, request, context):
        datos = {
            "San José":   (26, "Soleado", "65%"),
            "Cartago":    (18, "Nublado", "80%"),
            "Limón":      (30, "Lluvioso", "90%"),
            "Guanacaste": (34, "Muy soleado", "45%"),
        }
        ciudad = request.ciudad
        temp, cond, hum = datos.get(ciudad, (22, "Parcialmente nublado", "70%"))
        temp += random.uniform(-1.5, 1.5)

        return clima_pb2.ClimaResponse(
            ciudad=ciudad,
            temperatura=round(temp, 1),
            condicion=cond,
            humedad=hum,
        )

def serve():
    server = grpc.server(futures.ThreadPoolExecutor(max_workers=10))
    clima_pb2_grpc.add_ClimaServiceServicer_to_server(ClimaServicer(), server)
    server.add_insecure_port('[::]:50051')
    server.start()
    print("Servidor gRPC corriendo en puerto 50051...")
    server.wait_for_termination()

if __name__ == '__main__':
    serve()