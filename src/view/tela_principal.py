import flet as ft


class TelaPrincipal(ft.View):
    def __init__(self, pagina:ft.Page):
        super().__init__()
       
        self.pagina = pagina
        self.route="/tela_principal"
        self.bgcolor="#DBDAD8"
        titulo = ft.Text(value="Seja bem vindo", size=30, color="#354C6B")
    
        

        self.horizontal_alignment="center"
        self.vertical_alignment="center"

        self.controls=[titulo]