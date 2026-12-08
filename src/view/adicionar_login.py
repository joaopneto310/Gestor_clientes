import flet as ft
from src.model.login_clientes import Cliente

class CadastroCliente(ft.View):
    def __init__(self, pagina:ft.Page):
        super().__init__()
        self.pagina = pagina
        self.route="/adicionar"
        self.bgcolor="#DBDAD8"
        titulo = ft.Text(value="Cadastre seu Login", size=25, color="#354C6B")


        self.vertical_alignment="CENTER"
        self.horizontal_alignment="CENTER"

        self.campo_nome=ft.TextField(label="Nome")

        self.campo_senha=ft.TextField(label="senha")

       
        botao_cadastrar= ft.FloatingActionButton(content="CADASTRAR",width=250, on_click=self.cadastrar,bgcolor="#59769C")
        
        botao_voltar= ft.Button(content="Volte para o login",
                                width=250, on_click=self.ir_para_login)

        
        self.controls=[titulo, self.campo_nome, self.campo_senha,botao_cadastrar,botao_voltar]

    def cadastrar(self):
        nome = self.campo_nome.value
        senha = self.campo_senha.value
        
        resultado =Cliente().cadastrar(nome, senha)

        if resultado == True:
            self.pagina.show_dialog(ft.SnackBar(content=" Sucesso ao realizar o login",bgcolor="#1DA367"))

        else:
            self.pagina.show_dialog(ft.SnackBar(content=" Erro ao tentar realizar o login",bgcolor="#E43948"))


    async def ir_para_tela_principla(self):
            await self.pagina.push_route("/tela_principal")


    async def ir_para_login(self):
        await self.pagina.push_route("/login")