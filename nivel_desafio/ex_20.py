import random

class JogoForca:
    def __init__(self):
        self.palavras = ['MELISSA', 'CHOCOLATE', 'COMPUTADOR', 'UNIRUY', 'JOGO', 'FESTA', 'ANIVERSARIO', 'BOLO', 'PARALELEPIPEDO', 'COCA-COLA',
                         'BRASIL', 'COPA', 'FUTEBOL', 'HEXACAMPEAO', 'ESTADIO']
        self.resetar()
    
    def resetar(self):
        self.palavra = random.choice(self.palavras)
        self.letras_certas = ['_'] * len(self.palavra)
        self.tentativas = 6
        self.letras_tentadas = []
    
    def mostrar(self):
        print("\n" + "-" * 40)
        print("Palavra: " + ' '.join(self.letras_certas))
        print(f"Tentativas restantes: {self.tentativas}")
        print(f"Letras tentadas: {', '.join(sorted(self.letras_tentadas))}")
        print("-" * 40)
    
    def jogar(self):
        while True:
            print("\n" + "=" * 40)
            print("JOGO DA FORCA")
            print("=" * 40)
            print("1 - Jogar")
            print("2 - Sair")
            
            opcao = input("Escolha: ")
            
            if opcao == "1":
                self.resetar()
                self.partida()
            elif opcao == "2":
                print("Até logo")
                break
            else:
                print("Opção inválida")
    
    def partida(self):
        while self.tentativas > 0:
            self.mostrar()
            letra = input("Letra: ").upper()
            
            if letra in self.letras_tentadas:
                print("Já tentou essa letra")
                continue
            
            self.letras_tentadas.append(letra)
            
            if letra in self.palavra:
                for i in range(len(self.palavra)):
                    if self.palavra[i] == letra:
                        self.letras_certas[i] = letra
                print("Acertou")
                
                if '_' not in self.letras_certas:
                    print(f"\n PARABÉNS. Palavra: {self.palavra}")
                    break
            else:
                self.tentativas -= 1
                print(" Errou")
                
                if self.tentativas == 0:
                    print(f"\n ERRADO. Palavra: {self.palavra}")

jogo = JogoForca()
jogo.jogar()