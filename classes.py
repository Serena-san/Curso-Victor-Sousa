import time
 
 
class Casa:
    def __init__(
        self, cor: str, endereco: str, dono: str, lote: int, id: int, carro: object
    ):
        self.cor = cor
        self.endereco = endereco
        self.dono = dono
        self.lote = lote
        self.id = id
        self.carro = carro
 
    def desligar_agua(self):
        print("Desligando agua")
 
    def ligar_agua(self):
        print(f"ligando agua casa: {self.id}")
 
    def abrir_portao(self, carro_passando: str):
        if carro_passando == self.carro.placa:
            print(f"Abrindo portao para o carro {self.carro.modelo}")
            return True
        else:
            print("Carro incorreto")
            return False
 
 
class Carro:
    def __init__(self, cor: str, modelo: str, marca: str, placa: str):
        self.cor = cor
        self.modelo = modelo
        self.marca = marca
        self.placa = placa
 
    def andar_frente(self):
        print(f"{self.modelo} andando...")
 
    def parar(self):
        print(f"{self.modelo} parando...")
 
 
if __name__ == "__main__":
    fox = Carro("laranja", "Fox", "VW", "ABC123")
    banguela = Carro("Pretao", "Fastback", "FIAT", "TXC0I06")
    casa1 = Casa("branca", "rua 1", "Luis", 12, 1, banguela)
    casa2 = Casa("Azul", "rua 4", "Denis", 45, 2, fox)
    rodando = True
    tentativas = 0
    maximo_tentativas = 3
    while rodando:
        try:
            casa = int(input("digite a casa: 1 - 2 Digite sair 4 para sair :"))
            if casa == 4:
                rodando = False
                continue
        except Exception as e:
            print("Digite um numero valido")
            print(e)
            continue
        placa = input("Digite a placa ")
        if casa != 1 and casa != 2:
            print("Casa invalida")
            continue
        if casa == 1:
            resultado = casa1.abrir_portao(placa)
            if not resultado:
                tentativas = tentativas + 1
        if casa == 2:
            resultado = casa2.abrir_portao(placa)
            if not resultado:
                tentativas = tentativas + 1
        if tentativas > maximo_tentativas:
            rodando = False



class Chat:
    def __init__(self, username,password):
        self.username = username
        self.password = password
    
