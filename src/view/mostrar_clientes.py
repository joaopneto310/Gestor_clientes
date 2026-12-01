import flet as ft
from src.model.adicionar_clientes import Adicionarcliente


class MostrarClientes(ft.View):
    def __init__(self, pagina:ft.Page):
        super().__init__()
        self.pagina = pagina
        self.route="/mostrar"
        self.bgcolor="#DBDAD8"
        titulo = ft.Text(value="Clientes", size=18, color="#354C6B")


        self.vertical_alignment="CENTER"
        self.horizontal_alignment="CENTER"


        self.controls=[titulo]