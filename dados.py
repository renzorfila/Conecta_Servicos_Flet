from modelos import Prestador, ServicoPorHora, ServicoFixo, ServicoComVisita

# Contas de demonstração. Os dados ficam em memória enquanto a aplicação estiver aberta.
cliente_demo = None
# === ETAPA 2 (APOIO): MASSA DE DADOS INICIAL ===
marcos = Prestador(
    "Marcos Lima", "Indaiatuba",
    "Eletricista residencial com experiência em instalações e pequenos reparos.",
    "(19) 99999-1000", "Segunda a sexta: 08h às 18h | Sábado: 08h às 12h"
)
joana = Prestador("Joana Alves", "Salto", "Designer gráfica e professora de tecnologia.", "(11) 98888-2000", "Segunda a sábado: 09h às 17h")
paulo = Prestador("Paulo Reis", "Itu", "Técnico em informática e manutenção de computadores.", "(11) 97777-3000", "A combinar")
camila = Prestador("Camila Souza", "Indaiatuba", "Profissional de limpeza residencial.", "(19) 96666-4000", "Terça a sábado: 08h às 16h")

servicos = [
    ServicoPorHora("Eletricista residencial", "Reformas e Reparos", "Instalações, troca de tomadas e pequenos reparos elétricos.", 60.00, marcos),
    ServicoFixo("Criação de logotipo", "Design e Tecnologia", "Criação de identidade visual para pequenos negócios.", 250.00, joana),
    ServicoComVisita("Conserto de notebook", "Assistência Técnica", "Diagnóstico e manutenção de notebooks e computadores.", 50.00, paulo, 40.00),
    ServicoPorHora("Aula particular de Python", "Aulas e Consultoria", "Aulas introdutórias de lógica e programação Python.", 80.00, joana),
    ServicoFixo("Limpeza residencial", "Serviços Domésticos", "Limpeza geral de casas e apartamentos.", 180.00, camila),
    ServicoPorHora("Montagem de móveis", "Reformas e Reparos", "Montagem e instalação de móveis residenciais.", 55.00, marcos),
]

for profissional in [marcos, joana, paulo, camila]:
    for servico in servicos:
        if servico.get_prestador() is profissional:
            profissional.adicionar_servico(servico)
