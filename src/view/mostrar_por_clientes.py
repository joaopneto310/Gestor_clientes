import flet as ft


class Mostraralguns(ft.View):
    def __init__(self, pagina:ft.Page):
        super().__init__()
       
        self.pagina = pagina
        self.route="/mostrar_alguns"
        self.bgcolor="#DBDAD8"
        titulo = ft.Text(value="Dados do clientes logado", size=30, color="#354C6B")
        

        self.horizontal_alignment="center"
        self.vertical_alignment="center"

        self.controls=[titulo]