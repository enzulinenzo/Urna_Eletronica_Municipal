# URNA ELETRONICA A3
# Versão otimizada mantendo apenas estruturas básicas e POO ensinadas

class Candidato:
    def __init__(self, nome, partido, numero):
        self.nome = nome
        self.partido = partido
        self.numero = numero
        self.votos = 0

    def ReceberVoto(self):
        self.votos += 1

    def ExibirDados(self):
        print(f"Candidato: {self.nome}")
        print(f"Partido: {self.partido}")


class CandidatoVereador(Candidato):
    pass


class CandidatoPrefeito(Candidato):
    def __init__(self, nome, partido, vice, numero):
        super().__init__(nome, partido, numero)
        self.vice = vice

    def ExibirDados(self):
        super().ExibirDados()
        print(f"Vice: {self.vice}")


# Instanciação direta nas listas (elimina 30 variáveis desnecessárias)
lista_Vereadores = [
    CandidatoVereador("Capivara Macabra", "Partido Democrata Revolucionário (PDR)", 51687),
    CandidatoVereador("Kim Pinheiro", "MISTÃO", 14067),
    CandidatoVereador("Manoel Gomes", "AVALANCHE", 70311),
    CandidatoVereador("Régis Tadeu", "MISTÃO", 14555),
    CandidatoVereador("Didi Magnussen", "Partido Máster Brasiliense (PMB)", 67228),
    CandidatoVereador("Cirilo Almenara", "Partido da Dentadura Torta (PDT)", 12499),
    CandidatoVereador("Dudu Liso", "Movimento Data Base (MDB)", 15888),
    CandidatoVereador("Gilberto Barros", "Partido Social do Kasino (PSK)", 87006),
    CandidatoVereador("Rosane da Padaria", "Partido da Dentadura Torta (PDT)", 12224),
    CandidatoVereador("Nando Moura", "MISTÃO", 14777),
    CandidatoVereador("Marquinhos dos Santos", "AVALANCHE", 70651),
    CandidatoVereador("Rocrisvaldo Torres", "Movimento Data Base (MDB)", 15333),
    CandidatoVereador("Luciano Egípcio", "Partido da Tesla (PT)", 13008),
    CandidatoVereador("Vitória Delgado", "Partido Democrata Revolucionário (PDR)", 51348),
    CandidatoVereador("Flavio Alves", "Partido da Tesla (PT)", 13137),
    CandidatoVereador("Reinaldo de Toninho", "Partido da Dentadura Torta (PDT)", 12996),
    CandidatoVereador("Catarina Dentinho", "Partido Capitalista Olfato (PCO)", 29789),
    CandidatoVereador("Patricia Campos", "Partido do Liberalismo (PL)", 22581),
    CandidatoVereador("Vadão do Ginásio", "AVALANCHE", 70070),
    CandidatoVereador("Bob Torres", "MISTÃO", 14114),
    CandidatoVereador("Pedro Paulo Silva", "Partido do Liberalismo (PL)", 22331),
    CandidatoVereador("Lucia Caminos", "Partido do Liberalismo (PL)", 22026),
    CandidatoVereador("Jason Duval", "Partido Social do Kasino (PSK)", 87026),
    CandidatoVereador("Dominic Toretto", "MISTÃO", 14001),
    CandidatoVereador("Mickey Mouse", "Partido Máster Brasiliense (PMB)", 67445)
]

lista_Prefeitos = [
    CandidatoPrefeito("Daniel Vorcaro", "Partido Máster Brasiliense (PMB)", "Cão Orelha", 67),
    CandidatoPrefeito("Nico Barreiros", "Partido da Tecnocracia (PTec)", "João Luiz Costa", 80),
    CandidatoPrefeito("Coronel Natalino", "Partido do Liberalismo (PL)", "Sargento Rocha", 22),
    CandidatoPrefeito("Wenceslau Ambrosini", "MISTÃO", "Lucivaldo Diniz", 14),
    CandidatoPrefeito("Silvio Silva", "Movimento Data Base (MDB)", "Winston Fernandez", 15)
]


class UrnaEletronica:
    def __init__(self, lista_Vereadores, lista_Prefeitos, senhaUrna):
        self.lista_Vereadores = lista_Vereadores
        self.lista_Prefeitos = lista_Prefeitos
        self.senhaUrna = senhaUrna
        self.total_Eleitores = 0
        self.votos_Descartados = {
            "brancoVer": 0,
            "nuloVer": 0,
            "brancoPref": 0,
            "nuloPref": 0
        }

    # Centraliza a confirmação de voto (evita repetição de código)
    def ConfirmarVoto(self):
        while True:
            confirmar = input("\nCONFIRMAR? (Digite SIM para confirmar ou NAO para corrigir): ").strip().upper()
            if confirmar == "SIM" or confirmar == "S":
                return True
            elif confirmar == "NAO" or confirmar == "NÃO" or confirmar == "N":
                print("Voto cancelado. Digite novamente.")
                return False
            else:
                print("Opção inválida! Digite SIM ou NAO.")

    # Método unificado para votar em qualquer cargo
    def ProcessarVoto(self, titulo, lista_candidatos, chave_branco, chave_nulo):
        while True:
            print(f"\n--- {titulo} ---")
            digitarNum = input("Digite o número do candidato (ou BRANCO): ").strip().upper()

            if digitarNum == "":
                print("Nenhum valor digitado. Tente novamente.")
                continue

            if digitarNum == "BRANCO":
                print("VOTO EM BRANCO")
                if self.ConfirmarVoto():
                    self.votos_Descartados[chave_branco] += 1
                    break
            else:
                encontrou = False
                for candidato in lista_candidatos:
                    if str(candidato.numero) == digitarNum:
                        candidato.ExibirDados()
                        encontrou = True
                        if self.ConfirmarVoto():
                            candidato.ReceberVoto()
                            return
                        break

                if not encontrou:
                    print("NÚMERO INEXISTENTE - VOTO NULO")
                    if self.ConfirmarVoto():
                        self.votos_Descartados[chave_nulo] += 1
                        break

    # Exibe a cola de candidatos para facilitar testes
    def ListarCandidatos(self):
        print("\n" + "=" * 40)
        print("        CANDIDATOS A VEREADOR")
        print("=" * 40)
        for v in self.lista_Vereadores:
            print(f"[{v.numero}] {v.nome} - {v.partido}")

        print("\n" + "=" * 40)
        print("        CANDIDATOS A PREFEITO")
        print("=" * 40)
        for p in self.lista_Prefeitos:
            print(f"[{p.numero}] {p.nome} (Vice: {p.vice}) - {p.partido}")

    # Calcula vencedor ou empate usando apenas laços básicos
    def ExibirResultadoCargo(self, titulo, lista_candidatos, chave_branco, chave_nulo):
        print(f"\n--     {titulo}      --")
        votos_validos = 0
        maior_voto = 0
        vencedores = []

        for candidato in lista_candidatos:
            print(f"Candidato: {candidato.nome} ({candidato.partido}): {candidato.votos} votos")
            votos_validos += candidato.votos

            if candidato.votos > maior_voto:
                maior_voto = candidato.votos
                vencedores = [candidato.nome]
            elif candidato.votos == maior_voto and maior_voto > 0:
                vencedores.append(candidato.nome)

        print(f"\nVotos Válidos: {votos_validos}")
        print(f"Brancos: {self.votos_Descartados[chave_branco]} votos")
        print(f"Nulos: {self.votos_Descartados[chave_nulo]} votos")

        if maior_voto == 0:
            print("Resultado: Nenhum voto válido registrado.")
        elif len(vencedores) == 1:
            print(f"ELEITO / MAIS VOTADO: {vencedores[0]} com {maior_voto} votos!")
        else:
            print(f"EMPATE ({maior_voto} votos): " + ", ".join(vencedores))

        print("#" * 40)

    def ApuracaoVotos(self):
        print("\n" + "#" * 40)
        print("         APURAÇÃO DOS VOTOS")
        print(f"   Total de eleitores que votaram: {self.total_Eleitores}")
        print("#" * 40)

        self.ExibirResultadoCargo("VEREADOR", self.lista_Vereadores, "brancoVer", "nuloVer")
        self.ExibirResultadoCargo("PREFEITO", self.lista_Prefeitos, "brancoPref", "nuloPref")

    def iniciarVotacao(self):
        while True:
            print("\n" + "-" * 40)
            print("           JUSTIÇA ELEITORAL")
            print("-" * 40)
            print("1 - Iniciar Nova Votação")
            print("2 - Consultar Lista de Candidatos")
            print("3 - Encerrar Votação (Área do Mesário)")

            opcao = input("Escolha uma opção: ").strip()

            if opcao == "1":
                self.ProcessarVoto("VEREADOR", self.lista_Vereadores, "brancoVer", "nuloVer")
                self.ProcessarVoto("PREFEITO", self.lista_Prefeitos, "brancoPref", "nuloPref")
                self.total_Eleitores += 1
                print("\nFIM - Voto computado com sucesso!")

            elif opcao == "2":
                self.ListarCandidatos()

            elif opcao == "3":
                digiSenha = input("Digite a senha da urna: ").strip()
                if digiSenha == self.senhaUrna:
                    self.ApuracaoVotos()
                    break
                else:
                    print("Senha incorreta! Tente novamente.\n")

            else:
                print("\nOpção Inválida! Digite 1, 2 ou 3.\n")


# Iniciando a urna:
urna = UrnaEletronica(lista_Vereadores, lista_Prefeitos, "40028922")
urna.iniciarVotacao()