# === ETAPA 1: CLASSES BASE E ENCAPSULAMENTO ===
class Pessoa:
    def __init__(self, nome):
        self.__nome = ""
        self.set_nome(nome)

    def get_nome(self):
        return self.__nome

    def set_nome(self, nome):
        nome = nome.strip()
        if not nome:
            raise ValueError("O nome não pode ficar vazio.")
        self.__nome = nome

    def __str__(self):
        return self.get_nome()


# === ETAPA 3: HERANÇA E POLIMORFISMO ===
class Cliente(Pessoa):
    def __init__(self, nome, cidade="Indaiatuba"):
        super().__init__(nome)
        self.__cidade = cidade
        self.__contratos = []
        self.__favoritos = []
        self.__notificacoes = []

    def get_cidade(self):
        return self.__cidade

# === ETAPA 2: REGRAS DE NEGÓCIO E __str__ ===
    def contratar(self, servico, horas=1):
        contrato = Contrato(self, servico, horas)
        self.__contratos.append(contrato)
        self.adicionar_notificacao(f"Você contratou: {servico.get_nome()}.")
        return contrato

    def get_contratos(self):
        return list(self.__contratos)

    def total_gasto(self):
        return sum(c.get_total() for c in self.__contratos)

    def adicionar_favorito(self, servico):
        if servico not in self.__favoritos:
            self.__favoritos.append(servico)
            self.adicionar_notificacao(f"{servico.get_nome()} foi adicionado aos favoritos.")

    def remover_favorito(self, servico):
        if servico in self.__favoritos:
            self.__favoritos.remove(servico)

    def get_favoritos(self):
        return list(self.__favoritos)

    def eh_favorito(self, servico):
        return servico in self.__favoritos

    def adicionar_notificacao(self, mensagem):
        self.__notificacoes.insert(0, mensagem)

    def get_notificacoes(self):
        return list(self.__notificacoes)

    def __str__(self):
        return f"Cliente: {self.get_nome()}"


class Prestador(Pessoa):
    def __init__(self, nome, cidade, descricao="Profissional autônomo", contato="", disponibilidade="A combinar"):
        super().__init__(nome)
        self.__cidade = cidade
        self.__descricao = descricao
        self.__contato = contato
        self.__disponibilidade = disponibilidade
        self.__servicos = []
        self.__notificacoes = []

    def get_cidade(self):
        return self.__cidade

    def get_descricao(self):
        return self.__descricao

    def set_descricao(self, descricao):
        if not descricao.strip():
            raise ValueError("A apresentação profissional não pode ficar vazia.")
        self.__descricao = descricao.strip()

    def get_contato(self):
        return self.__contato

    def set_contato(self, contato):
        self.__contato = contato.strip()

    def get_disponibilidade(self):
        return self.__disponibilidade

    def set_disponibilidade(self, disponibilidade):
        if not disponibilidade.strip():
            raise ValueError("Informe seus dias e horários disponíveis.")
        self.__disponibilidade = disponibilidade.strip()
        self.adicionar_notificacao("Sua disponibilidade foi atualizada.")

    def adicionar_servico(self, servico):
        if servico.get_prestador() is not self:
            raise ValueError("O serviço precisa estar vinculado ao seu perfil.")
        self.__servicos.append(servico)
        self.adicionar_notificacao(f"Seu serviço '{servico.get_nome()}' foi cadastrado.")

    def remover_servico(self, servico):
        if servico in self.__servicos:
            self.__servicos.remove(servico)

    def get_servicos(self):
        return list(self.__servicos)

    def adicionar_notificacao(self, mensagem):
        self.__notificacoes.insert(0, mensagem)

    def get_notificacoes(self):
        return list(self.__notificacoes)

    def __str__(self):
        return f"Prestador: {self.get_nome()} ({self.__cidade})"


class Servico:
    def __init__(self, nome, categoria, descricao, preco_base, prestador):
        self._nome = nome
        self._categoria = categoria
        self._descricao = descricao
        self.__preco_base = 0
        self.set_preco_base(preco_base)
        self._prestador = prestador
        self.__avaliacoes = []

    def get_nome(self): return self._nome
    def get_categoria(self): return self._categoria
    def get_descricao(self): return self._descricao
    def get_prestador(self): return self._prestador
    def get_preco_base(self): return self.__preco_base

    def set_preco_base(self, preco):
        if float(preco) <= 0:
            raise ValueError("O preço precisa ser maior que zero.")
        self.__preco_base = float(preco)

# Polimorfismo: sobrescrita de calcular_preco e descricao_preco
    def calcular_preco(self, horas): return self.__preco_base
    def descricao_preco(self): return f"R$ {self.__preco_base:.2f} fixo"

    def avaliar(self, nota, comentario="", autor="Cliente"):
        if nota < 1 or nota > 5:
            raise ValueError("A nota deve estar entre 1 e 5.")
        if not comentario.strip():
            raise ValueError("Escreva um comentário para enviar sua avaliação.")
        self.__avaliacoes.append({"nota": int(nota), "comentario": comentario.strip(), "autor": autor})

    def get_avaliacoes(self):
        return list(self.__avaliacoes)

    def media_notas(self):
        if not self.__avaliacoes: return 0
        return sum(a["nota"] for a in self.__avaliacoes) / len(self.__avaliacoes)

    def quantidade_avaliacoes(self): return len(self.__avaliacoes)

    def __str__(self):
        return f"{self._nome} [{self._categoria}] - {self._prestador.get_nome()} - {self.descricao_preco()}"

v
class ServicoPorHora(Servico):
    def calcular_preco(self, horas):
        if horas <= 0: raise ValueError("A quantidade de horas deve ser maior que zero.")
        return self.get_preco_base() * horas
    def descricao_preco(self): return f"R$ {self.get_preco_base():.2f} por hora"


class ServicoFixo(Servico):
    def calcular_preco(self, horas): return self.get_preco_base()
    def descricao_preco(self): return f"R$ {self.get_preco_base():.2f} por serviço"


class ServicoComVisita(Servico):
    def __init__(self, nome, categoria, descricao, preco_base, prestador, taxa_visita):
        super().__init__(nome, categoria, descricao, preco_base, prestador)
        self.__taxa_visita = float(taxa_visita)
    def calcular_preco(self, horas):
        if horas <= 0: raise ValueError("A quantidade de horas deve ser maior que zero.")
        return self.__taxa_visita + self.get_preco_base() * horas
    def descricao_preco(self):
        return f"R$ {self.get_preco_base():.2f} por hora + visita de R$ {self.__taxa_visita:.2f}"


class Contrato:
    def __init__(self, cliente, servico, horas):
        if horas <= 0: raise ValueError("A quantidade de horas deve ser maior que zero.")
        self.__cliente = cliente
        self.__servico = servico
        self.__horas = horas
        self.__total = servico.calcular_preco(horas) # Chamada polimórfica em Contrato.__init__
        self.__concluido = False
        self.__avaliado = False

    def get_cliente(self): return self.__cliente
    def get_servico(self): return self.__servico
    def get_horas(self): return self.__horas
    def get_total(self): return self.__total
    def esta_concluido(self): return self.__concluido
    def esta_avaliado(self): return self.__avaliado
    def concluir(self):
        self.__concluido = True
        self.__servico.get_prestador().adicionar_notificacao(f"O serviço '{self.__servico.get_nome()}' foi marcado como concluído pelo cliente.")


# === ETAPA 2: REGRAS DE NEGÓCIO E __str__ ===
    def avaliar(self, nota, comentario):
        if not self.__concluido: raise ValueError("Conclua o serviço antes de avaliar.")
        if self.__avaliado: raise ValueError("Este serviço já foi avaliado.")
        self.__servico.avaliar(nota, comentario, self.__cliente.get_nome())
        self.__avaliado = True
        self.__servico.get_prestador().adicionar_notificacao(f"Você recebeu uma nova avaliação para '{self.__servico.get_nome()}'.")

    def __str__(self):
        situacao = "Concluído" if self.__concluido else "Em andamento"
        return f"{self.__servico.get_nome()} - {self.__horas}h - R$ {self.__total:.2f} - {situacao}"
