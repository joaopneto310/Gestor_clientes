import flet as ft
from src.model.adicionar_clientes import Adicionarcliente



class AdicionarEmpresa(ft.View):
    def __init__(self, pagina:ft.Page):
        super().__init__()
       
        self.pagina = pagina
        self.route="/adicionar_empresa"
        self.bgcolor="#DBDAD8"
        titulo = ft.Text(value="Adicione sua empresa", size=30, color="#354C6B")

        self.campo_nome = ft.TextField(label="Nome")
        self.campo_empresa = ft.TextField(label="Empresa")
        self.campo_telefone = ft.TextField(label="Telefone")
        self.campo_email = ft.TextField(label="Email")
        self.campo_data = ft.TextField(label="Data do ultimo contato")
                
        
                
        botao_cadastrar = ft.Button(content="Criar",width=250, on_click=self.cadastrar)

        self.horizontal_alignment="center"
        self.vertical_alignment="center"

        self.controls=[titulo, self.campo_nome, self.campo_empresa, self.campo_telefone, self.campo_email, self.campo_data, botao_cadastrar]

    def cadastrar(self):
        nome= self.campo_nome.value
        empresa = self.campo_empresa.value
        telefone= self.campo_telefone.value
        email = self.campo_email.value
        data = self.campo_data.value
        resultado = Adicionarcliente().adicionar(nome, empresa, telefone, email, data)
        if resultado:
            self.pagina.show_dialog(ft.SnackBar(content=" Sucesso ao realizar o cadastro",bgcolor="#1DA367"))