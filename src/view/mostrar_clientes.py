import flet as ft
from src.model.adicionar_clientes import Adicionarcliente


class MostrarClientes(ft.View):
    def __init__(self, pagina:ft.Page):
        super().__init__()
        self.pagina = pagina
        self.route="/mostrar"
        self.bgcolor="#E1DDD4"
        titulo = ft.Text(value="Gerenciamento de Clientes 📊", size=18, color="#849FC5")


        self.vertical_alignment="CENTER"
        self.horizontal_alignment="CENTER"

        self.campo_nome=ft.TextField(label="Nome")

        self.campo_empresa=ft.TextField(label="Empresa")

        self.controls=[titulo, self.campo_nome, self.campo_empresa]