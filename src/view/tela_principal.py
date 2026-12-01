import flet as ft


class TelaPrincipal(ft.View):
    def __init__(self, pagina:ft.Page):
        super().__init__()
        self.pagina = pagina
        self.route="/tela_principal"
        self.bgcolor="#E1DDD4"
        titulo = ft.Text(value="Seja bem vindo", size=18, color="#849FC5")
