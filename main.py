# === ETAPA 4: INTERFACE E EXECUÇÃO (FLET) ===
import flet as ft

from modelos import Cliente, ServicoPorHora, ServicoFixo, ServicoComVisita
from dados import servicos, marcos, joana, paulo, camila

AZUL = "#082B63"
AZUL_CLARO = "#EAF2FF"
FUNDO = "#F5F7FB"
CINZA = "#64748B"
BRANCO = "#FFFFFF"

cliente_demo = Cliente("Ana Oliveira", "Indaiatuba")
profissional_demo = marcos


def moeda(valor):
    return f"R$ {valor:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")


def main(page: ft.Page):
    page.title = "Conecta Serviços"
    page.theme_mode = ft.ThemeMode.LIGHT
    page.bgcolor = FUNDO
    page.padding = 0
    page.window_width = 1200
    page.window_height = 850
    page.window_min_width = 850
    page.window_min_height = 650

    usuario = {"tipo": None, "objeto": None}
    corpo = ft.Column(expand=True, scroll=ft.ScrollMode.AUTO, spacing=16)
    titulo = ft.Text("", size=25, weight=ft.FontWeight.BOLD, color=AZUL)

    def aviso(mensagem):
        page.snack_bar = ft.SnackBar(content=ft.Text(mensagem))
        page.snack_bar.open = True
        page.update()

    def fechar_dialog():
        page.pop_dialog()
        page.update()

    def abrir_dialog(dialog):
        page.show_dialog(dialog)

    def mostrar_notificacoes():
        corpo.controls.clear()
        avisos = usuario["objeto"].get_notificacoes()
        if not avisos:
            corpo.controls.append(ft.Text("Você ainda não tem notificações.", color=CINZA))
        else:
            for mensagem in avisos:
                corpo.controls.append(ft.Container(
                    bgcolor=BRANCO, border_radius=12, padding=15,
                    content=ft.Row(controls=[ft.Icon(ft.Icons.NOTIFICATIONS_OUTLINED, color=AZUL), ft.Text(mensagem, expand=True)])
                ))
        titulo.value = "Notificações"
        page.update()

    def mostrar_avaliacoes(servico):
        avaliacoes = servico.get_avaliacoes()
        itens = [ft.Text(f"Avaliação média: {servico.media_notas():.1f}/5 ({len(avaliacoes)} avaliações)", weight=ft.FontWeight.BOLD, color=AZUL)]
        if not avaliacoes:
            itens.append(ft.Text("Este serviço ainda não recebeu avaliações.", color=CINZA))
        for avaliacao in avaliacoes:
            itens.append(ft.Container(
                bgcolor="#F5F7FB", border_radius=10, padding=10,
                content=ft.Column(spacing=4, controls=[
                    ft.Row(controls=[ft.Text("★" * avaliacao["nota"], color="#D69B19"), ft.Text(avaliacao["autor"], weight=ft.FontWeight.BOLD)]),
                    ft.Text(avaliacao["comentario"]),
                ])
            ))
        return itens

    def abrir_perfil_publico(prestador):
        controles = [
            ft.Text(prestador.get_nome(), size=21, weight=ft.FontWeight.BOLD, color=AZUL),
            ft.Text(f"{prestador.get_cidade()} • Profissional autônomo", color=CINZA),
            ft.Text(prestador.get_descricao()),
            ft.Text(f"Contato: {prestador.get_contato() or 'Não informado'}"),
            ft.Text("Disponibilidade", weight=ft.FontWeight.BOLD, color=AZUL),
            ft.Text(prestador.get_disponibilidade()),
            ft.Divider(),
            ft.Text("Serviços oferecidos", weight=ft.FontWeight.BOLD, color=AZUL),
        ]
        for servico in prestador.get_servicos():
            controles.append(ft.Container(
                bgcolor="#F5F7FB", border_radius=10, padding=10,
                content=ft.Column(spacing=4, controls=[
                    ft.Text(servico.get_nome(), weight=ft.FontWeight.BOLD),
                    ft.Text(servico.get_descricao(), size=12, color=CINZA),
                    ft.Text(servico.descricao_preco(), color=AZUL, weight=ft.FontWeight.BOLD),
                ])
            ))
        dialog = ft.AlertDialog(
            modal=True,
            title=ft.Text("Perfil público do profissional"),
            content=ft.Column(controls=controles, tight=True, scroll=ft.ScrollMode.AUTO, width=520),
            actions=[ft.Button(content="Fechar", on_click=lambda e: fechar_dialog())],
        )
        abrir_dialog(dialog)

    def abrir_detalhes(servico):
        prestador = servico.get_prestador()
        controles = [
            ft.Text(servico.get_categoria(), color=CINZA),
            ft.Text(servico.get_descricao()),
            ft.Text(f"Preço: {servico.descricao_preco()}", weight=ft.FontWeight.BOLD, color=AZUL),
            ft.Text(f"Profissional: {prestador.get_nome()} • {prestador.get_cidade()}"),
            ft.Text(f"Disponibilidade: {prestador.get_disponibilidade()}", size=12, color=CINZA),
        ]
        controles.extend(mostrar_avaliacoes(servico))
        botoes = [ft.Button(content="Ver perfil público", on_click=lambda e: (fechar_dialog(), abrir_perfil_publico(prestador)))]
        if usuario["tipo"] == "cliente":
            botoes.append(ft.Button(content="Favoritar" if not cliente_demo.eh_favorito(servico) else "Remover favorito", on_click=lambda e: alternar_favorito(servico)))
            botoes.append(ft.Button(content="Contratar", bgcolor=AZUL, color=BRANCO, on_click=lambda e: (fechar_dialog(), abrir_contratacao(servico))))
        dialog = ft.AlertDialog(modal=True, title=ft.Text(servico.get_nome(), color=AZUL, weight=ft.FontWeight.BOLD),
            content=ft.Column(controls=controles, tight=True, scroll=ft.ScrollMode.AUTO, width=520), actions=botoes)
        abrir_dialog(dialog)

    def alternar_favorito(servico):
        if cliente_demo.eh_favorito(servico):
            cliente_demo.remover_favorito(servico)
            aviso("Serviço removido dos favoritos.")
        else:
            cliente_demo.adicionar_favorito(servico)
            aviso("Serviço adicionado aos favoritos.")
        fechar_dialog()

    def abrir_contratacao(servico):
        horas = ft.TextField(label="Quantidade de horas", value="1", width=180)
        eh_fixo = isinstance(servico, ServicoFixo)
        horas.visible = not eh_fixo

        def confirmar(e):
            try:
                quantidade = 1 if eh_fixo else int(horas.value)
                contrato = cliente_demo.contratar(servico, quantidade)
                prestador.adicionar_notificacao(f"Você recebeu uma nova solicitação para '{servico.get_nome()}'.")
                fechar_dialog()
                aviso(f"Solicitação registrada! Total: {moeda(contrato.get_total())}")
            except (ValueError, TypeError) as erro:
                aviso(str(erro))

        prestador = servico.get_prestador()
        dialog = ft.AlertDialog(modal=True, title=ft.Text("Confirmar contratação"),
            content=ft.Column(tight=True, controls=[ft.Text(servico.get_nome(), weight=ft.FontWeight.BOLD), horas,
                ft.Text("O profissional receberá uma notificação da solicitação.", size=12, color=CINZA)]),
            actions=[ft.Button(content="Cancelar", on_click=lambda e: fechar_dialog()),
                     ft.Button(content="Confirmar", bgcolor=AZUL, color=BRANCO, on_click=confirmar)])
        abrir_dialog(dialog)

    def abrir_avaliacao(contrato):
        nota = ft.Dropdown(label="Sua nota", value="5", width=180,
            options=[ft.dropdown.Option(str(n)) for n in range(1, 6)])
        comentario = ft.TextField(label="Conte como foi sua experiência", multiline=True, min_lines=3, max_lines=5, width=430)

        def salvar(e):
            try:
                contrato.avaliar(int(nota.value), comentario.value or "")
                fechar_dialog()
                aviso("Avaliação enviada. Obrigado pelo comentário!")
                mostrar_contratos()
            except ValueError as erro:
                aviso(str(erro))

        abrir_dialog(ft.AlertDialog(modal=True, title=ft.Text("Avaliar serviço"),
            content=ft.Column(tight=True, controls=[ft.Text(contrato.get_servico().get_nome()), nota, comentario]),
            actions=[ft.Button(content="Cancelar", on_click=lambda e: fechar_dialog()),
                     ft.Button(content="Enviar avaliação", bgcolor=AZUL, color=BRANCO, on_click=salvar)]))

    def cartao_servico(servico):
        prestador = servico.get_prestador()
        acoes = [ft.Button(content="Ver detalhes", on_click=lambda e, s=servico: abrir_detalhes(s))]
        if usuario["tipo"] == "cliente":
            acoes.insert(0, ft.Button(content="★" if cliente_demo.eh_favorito(servico) else "☆",
                on_click=lambda e, s=servico: alternar_favorito(s)))
        return ft.Container(bgcolor=BRANCO, border_radius=14, padding=16,
            content=ft.Column(spacing=8, controls=[
                ft.Text(servico.get_categoria(), size=11, color=CINZA),
                ft.Text(servico.get_nome(), size=16, weight=ft.FontWeight.BOLD, color=AZUL),
                ft.Text(servico.get_descricao(), size=12, color=CINZA, max_lines=3),
                ft.Text(f"{prestador.get_nome()} • {prestador.get_cidade()}", size=12),
                ft.Text(servico.descricao_preco(), weight=ft.FontWeight.BOLD, color=AZUL),
                ft.Row(controls=acoes, wrap=True),
            ]))

    def mostrar_catalogo():
        corpo.controls.clear()
        busca = ft.TextField(hint_text="Buscar serviço ou profissional...", expand=True)
        categorias = sorted(set(s.get_categoria() for s in servicos))
        filtro = ft.Dropdown(label="Categoria", value="Todas", width=220,
            options=[ft.dropdown.Option("Todas")] + [ft.dropdown.Option(c) for c in categorias])
        grade = ft.Column(spacing=12)

        def atualizar(e=None):
            termo = (busca.value or "").lower().strip()
            categoria = filtro.value or "Todas"
            encontrados = [s for s in servicos if (not termo or termo in (s.get_nome()+" "+s.get_categoria()+" "+s.get_descricao()+" "+s.get_prestador().get_nome()).lower())
                and (categoria == "Todas" or s.get_categoria() == categoria)]
            grade.controls.clear()
            if encontrados:
                grade.controls.append(ft.ResponsiveRow(controls=[ft.Container(content=cartao_servico(s), col={"sm":12,"md":6,"lg":4}) for s in encontrados], spacing=12, run_spacing=12))
            else:
                grade.controls.append(ft.Text("Nenhum serviço encontrado.", color=CINZA))
            page.update()

        busca.on_change = atualizar
        filtro.on_change = atualizar
        corpo.controls.extend([ft.Text("Encontre profissionais e serviços disponíveis.", color=CINZA), ft.Row(controls=[busca, filtro]), grade])
        atualizar()
        titulo.value = "Explorar serviços"
        page.update()

    def mostrar_contratos():
        corpo.controls.clear()
        contratos = cliente_demo.get_contratos()
        if not contratos:
            corpo.controls.append(ft.Text("Você ainda não realizou contratações.", color=CINZA))
        for contrato in contratos:
            servico = contrato.get_servico()
            status = "Concluído" if contrato.esta_concluido() else "Solicitado / em andamento"
            botoes = []
            if not contrato.esta_concluido():
                botoes.append(ft.Button(content="Marcar como concluído", on_click=lambda e, c=contrato: concluir_contrato(c)))
            elif not contrato.esta_avaliado():
                botoes.append(ft.Button(content="Avaliar com comentário", on_click=lambda e, c=contrato: abrir_avaliacao(c)))
            else:
                botoes.append(ft.Text("Avaliado", color="#15803D"))
            corpo.controls.append(ft.Container(bgcolor=BRANCO, border_radius=12, padding=15,
                content=ft.Column(controls=[ft.Text(servico.get_nome(), weight=ft.FontWeight.BOLD, color=AZUL),
                    ft.Text(f"Profissional: {servico.get_prestador().get_nome()}"), ft.Text(f"Status: {status}"),
                    ft.Text(f"Total: {moeda(contrato.get_total())}"), ft.Row(controls=botoes)])))
        corpo.controls.insert(0, ft.Text(f"Total contratado: {moeda(cliente_demo.total_gasto())}", weight=ft.FontWeight.BOLD, color=AZUL))
        titulo.value = "Minhas contratações"
        page.update()

    def concluir_contrato(contrato):
        contrato.concluir()
        mostrar_contratos()
        aviso("Serviço marcado como concluído.")

    def mostrar_favoritos():
        corpo.controls.clear()
        favoritos = cliente_demo.get_favoritos()
        if not favoritos:
            corpo.controls.append(ft.Text("Você ainda não salvou serviços favoritos.", color=CINZA))
        else:
            corpo.controls.extend([cartao_servico(s) for s in favoritos])
        titulo.value = "Meus favoritos"
        page.update()

    def mostrar_painel_profissional():
        corpo.controls.clear()
        meus = profissional_demo.get_servicos()
        corpo.controls.append(ft.Text("Gerencie os serviços publicados no seu perfil.", color=CINZA))
        corpo.controls.append(ft.Row(wrap=True, controls=[
            ft.Button(content="+ Adicionar serviço", bgcolor=AZUL, color=BRANCO, on_click=lambda e: abrir_cadastro_servico()),
            ft.Button(content="Editar disponibilidade", on_click=lambda e: abrir_disponibilidade()),
            ft.Button(content="Ver perfil público", on_click=lambda e: abrir_perfil_publico(profissional_demo)),
        ]))
        if not meus:
            corpo.controls.append(ft.Text("Você ainda não cadastrou serviços."))
        for servico in meus:
            corpo.controls.append(ft.Container(bgcolor=BRANCO, border_radius=12, padding=15,
                content=ft.Column(controls=[ft.Text(servico.get_nome(), weight=ft.FontWeight.BOLD, color=AZUL),
                    ft.Text(servico.get_descricao(), color=CINZA), ft.Text(servico.descricao_preco()),
                    ft.Row(controls=[ft.Button(content="Ver avaliações", on_click=lambda e, s=servico: abrir_detalhes(s)),
                        ft.Button(content="Excluir", on_click=lambda e, s=servico: excluir_servico(s))])])) )
        titulo.value = "Painel do profissional"
        page.update()

    def abrir_cadastro_servico():
        nome = ft.TextField(label="Nome do serviço")
        categoria = ft.Dropdown(label="Categoria", value="Reformas e Reparos", options=[ft.dropdown.Option(x) for x in ["Reformas e Reparos", "Design e Tecnologia", "Assistência Técnica", "Aulas e Consultoria", "Serviços Domésticos", "Beleza e Bem-estar", "Outros"]])
        descricao = ft.TextField(label="Descrição", multiline=True, min_lines=2, max_lines=4)
        preco = ft.TextField(label="Preço (R$)", value="50", keyboard_type=ft.KeyboardType.NUMBER)
        tipo = ft.Dropdown(label="Tipo de cobrança", value="Por hora", options=[ft.dropdown.Option("Por hora"), ft.dropdown.Option("Preço fixo")])

        def salvar(e):
            try:
                valor = float((preco.value or "").replace(",", "."))
                if not nome.value.strip() or not descricao.value.strip():
                    raise ValueError("Preencha o nome e a descrição do serviço.")
                if tipo.value == "Por hora":
                    novo = ServicoPorHora(nome.value.strip(), categoria.value, descricao.value.strip(), valor, profissional_demo)
                else:
                    novo = ServicoFixo(nome.value.strip(), categoria.value, descricao.value.strip(), valor, profissional_demo)
                profissional_demo.adicionar_servico(novo)
                servicos.append(novo)
                fechar_dialog()
                mostrar_painel_profissional()
                aviso("Serviço cadastrado e publicado no catálogo!")
            except ValueError as erro:
                aviso(str(erro))

        abrir_dialog(ft.AlertDialog(modal=True, title=ft.Text("Cadastrar novo serviço"),
            content=ft.Column(tight=True, controls=[nome, categoria, descricao, preco, tipo], scroll=ft.ScrollMode.AUTO, width=450),
            actions=[ft.Button(content="Cancelar", on_click=lambda e: fechar_dialog()), ft.Button(content="Publicar serviço", bgcolor=AZUL, color=BRANCO, on_click=salvar)]))

    def excluir_servico(servico):
        profissional_demo.remover_servico(servico)
        if servico in servicos:
            servicos.remove(servico)
        mostrar_painel_profissional()
        aviso("Serviço removido do catálogo.")

    def abrir_disponibilidade():
        campo = ft.TextField(label="Dias e horários disponíveis", value=profissional_demo.get_disponibilidade(), multiline=True, min_lines=2, width=430)
        def salvar(e):
            try:
                profissional_demo.set_disponibilidade(campo.value or "")
                fechar_dialog()
                mostrar_painel_profissional()
                aviso("Disponibilidade atualizada!")
            except ValueError as erro:
                aviso(str(erro))
        abrir_dialog(ft.AlertDialog(modal=True, title=ft.Text("Minha disponibilidade"), content=campo,
            actions=[ft.Button(content="Cancelar", on_click=lambda e: fechar_dialog()), ft.Button(content="Salvar", bgcolor=AZUL, color=BRANCO, on_click=salvar)]))

    def mostrar_perfil_proprio():
        corpo.controls.clear()
        nome = ft.Text(profissional_demo.get_nome(), size=21, weight=ft.FontWeight.BOLD, color=AZUL)
        corpo.controls.extend([nome, ft.Text(profissional_demo.get_descricao()), ft.Text(f"Cidade: {profissional_demo.get_cidade()}"),
            ft.Text(f"Contato: {profissional_demo.get_contato()}"), ft.Text(f"Disponibilidade: {profissional_demo.get_disponibilidade()}"),
            ft.Button(content="Editar disponibilidade", on_click=lambda e: abrir_disponibilidade()),
            ft.Button(content="Visualizar como público", on_click=lambda e: abrir_perfil_publico(profissional_demo))])
        titulo.value = "Meu perfil profissional"
        page.update()

    def navegar(destino):
        if destino == "inicio": mostrar_catalogo()
        elif destino == "contratos": mostrar_contratos()
        elif destino == "favoritos": mostrar_favoritos()
        elif destino == "painel": mostrar_painel_profissional()
        elif destino == "perfil": mostrar_perfil_proprio()
        elif destino == "notificacoes": mostrar_notificacoes()

    def sair(e=None):
        usuario["tipo"] = None
        usuario["objeto"] = None
        render_login()

    def render_login():
        page.clean()
        page.add(ft.Container(expand=True, alignment=ft.Alignment(0, 0), padding=30,
            content=ft.Container(width=650, bgcolor=BRANCO, border_radius=20, padding=30,
                content=ft.Column(horizontal_alignment=ft.CrossAxisAlignment.CENTER, spacing=16, controls=[
                    ft.Icon(ft.Icons.HUB, color=AZUL, size=48),
                    ft.Text("Conecta Serviços", size=28, weight=ft.FontWeight.BOLD, color=AZUL),
                    ft.Text("Escolha uma conta de demonstração para explorar a plataforma.", color=CINZA, text_align=ft.TextAlign.CENTER),
                    ft.Container(bgcolor=AZUL_CLARO, border_radius=12, padding=18, content=ft.Column(controls=[
                        ft.Text("Conta de cliente", weight=ft.FontWeight.BOLD, color=AZUL),
                        ft.Text("Ana Oliveira • Indaiatuba"),
                        ft.Button(content="Entrar como cliente", bgcolor=AZUL, color=BRANCO, on_click=lambda e: entrar("cliente")),
                    ])),
                    ft.Container(bgcolor="#F1F5F9", border_radius=12, padding=18, content=ft.Column(controls=[
                        ft.Text("Conta de profissional", weight=ft.FontWeight.BOLD, color=AZUL),
                        ft.Text("Marcos Lima • Eletricista • Indaiatuba"),
                        ft.Button(content="Entrar como profissional", bgcolor=AZUL, color=BRANCO, on_click=lambda e: entrar("profissional")),
                    ])),
                    ft.Text("Demonstração acadêmica: as alterações ficam em memória e são reiniciadas ao fechar o programa.", size=11, color=CINZA, text_align=ft.TextAlign.CENTER),
                ]))))

    def entrar(tipo):
        usuario["tipo"] = tipo
        usuario["objeto"] = cliente_demo if tipo == "cliente" else profissional_demo
        render_app()

    def render_app():
        page.clean()
        botoes = []
        if usuario["tipo"] == "cliente":
            botoes = [
                ft.Button(content="Explorar", on_click=lambda e: navegar("inicio")),
                ft.Button(content="Contratações", on_click=lambda e: navegar("contratos")),
                ft.Button(content="Favoritos", on_click=lambda e: navegar("favoritos")),
            ]
            nome_usuario = cliente_demo.get_nome()
        else:
            botoes = [
                ft.Button(content="Painel", on_click=lambda e: navegar("painel")),
                ft.Button(content="Meu perfil", on_click=lambda e: navegar("perfil")),
            ]
            nome_usuario = profissional_demo.get_nome()
        botoes.extend([
            ft.Button(content="Notificações", on_click=lambda e: navegar("notificacoes")),
            ft.Button(content="Sair", on_click=sair),
        ])
        cabecalho = ft.Container(bgcolor=AZUL, padding=14, content=ft.Row(wrap=True, alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
            controls=[ft.Row(controls=[ft.Icon(ft.Icons.HUB, color=BRANCO, size=28), ft.Text("Conecta Serviços", size=19, weight=ft.FontWeight.BOLD, color=BRANCO)]),
                ft.Row(wrap=True, controls=botoes)]))
        area = ft.Container(expand=True, padding=24, content=ft.Column(expand=True, controls=[titulo, corpo], spacing=16))
        rodape = ft.Container(padding=10, alignment=ft.Alignment(0, 0), content=ft.Text(f"Conectado como: {nome_usuario} • Projeto de Programação Orientada a Objetos", size=10, color=CINZA))
        page.add(ft.Column(expand=True, spacing=0, controls=[cabecalho, area, rodape]))
        if usuario["tipo"] == "cliente": navegar("inicio")
        else: navegar("painel")

    render_login()


if __name__ == "__main__":
    ft.run(main)
