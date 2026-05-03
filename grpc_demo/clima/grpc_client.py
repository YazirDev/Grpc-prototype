import grpc
import clima_pb2
import clima_pb2_grpc

def consultar_clima(ciudad):
    channel = grpc.insecure_channel('localhost:50051')
    stub = clima_pb2_grpc.ClimaServiceStub(channel)
    response = stub.GetClima(clima_pb2.ClimaRequest(ciudad=ciudad))
    return {
        'ciudad': response.ciudad,
        'temperatura': response.temperatura,
        'condicion': response.condicion,
        'humedad': response.humedad,
    }