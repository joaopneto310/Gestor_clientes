import flet as ft
from src.model.login_clientes import Cliente

class LoginClientes(ft.View):
    def __init__(self, pagina:ft.Page):
        super().__init__()
        self.pagina = pagina
        self.route="/login"
        self.bgcolor="#DBDAD8"
        titulo = ft.Text(value="Gerenciamento de Clientes 📊", size=25, color="#354C6B")


        self.vertical_alignment="CENTER"
        self.horizontal_alignment="CENTER"

        self.campo_nome=ft.TextField(label="Nome"
                                    )

        self.campo_senha=ft.TextField(label="Senha",
                                        password=True,
                                        can_reveal_password=True)

        botao_entrar= ft.FloatingActionButton(content="ENTRAR",width=190,height=50,on_click=self.logar,bgcolor="#354C6B")
        botao_para_cadastrar= ft.FloatingActionButton(content="CADASTRE-SE",width=190,height=35,bgcolor="#ffffff",on_click=self.ir_para_cadastro)
        self.controls=[titulo, self.campo_nome, self.campo_senha, botao_entrar,botao_para_cadastrar]



    async def ir_para_cadastro(self):
        await self.pagina.push_route("/adicionar")

    def logar(self):
        nome = self.campo_nome.value
        senha = self.campo_senha.value
        resultado = Cliente().verificar(nome,senha)

        if resultado:
            self.pagina.navigate("/tela_principal")
            self.pagina.show_dialog(ft.SnackBar(content="Sucesso ao realziar login",bgcolor="#1DA367"))

        else:
            self.pagina.show_dialog(ft.SnackBar(content=" Erro ao tentar efetuar o login",bgcolor="#E43948"))
            



            