# Conecta Serviços — versão demonstrativa

Aplicação acadêmica feita em Python com Flet e Programação Orientada a Objetos.

## Executar

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
py -m pip install -r requirements.txt
py main.py
```

## Contas de demonstração

Na primeira tela, escolha uma das opções:

- **Cliente:** Ana Oliveira (Indaiatuba)
- **Profissional:** Marcos Lima (Indaiatuba)

Não há senha nesta versão demonstrativa. As alterações são mantidas apenas enquanto o programa estiver aberto; ao fechar e iniciar novamente, os dados voltam ao estado inicial.

## Funcionalidades

### Cliente
- Explorar e filtrar serviços por categoria e texto.
- Consultar detalhes e perfil público do profissional.
- Ver disponibilidade, contato e serviços publicados.
- Adicionar e remover serviços dos favoritos.
- Contratar serviços e consultar contratações.
- Marcar contratação como concluída.
- Avaliar com nota de 1 a 5 e comentário.
- Receber notificações de ações importantes.

### Profissional
- Painel com seus serviços publicados.
- Cadastrar serviço por hora ou com preço fixo.
- Excluir serviços cadastrados.
- Atualizar dias e horários de disponibilidade.
- Consultar o perfil público e as avaliações dos serviços.
- Receber notificações de novas solicitações, conclusões e avaliações.

## Observação

Esta é uma demonstração com dados em memória, sem banco de dados, autenticação real, envio externo de notificações ou agenda com horários reserváveis. Esses recursos podem ser adicionados em uma próxima etapa.
