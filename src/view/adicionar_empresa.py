import flet as ft
from src.model.adicionar_clientes import Adicionarcliente
from datetime import datetime



class AdicionarEmpresa(ft.View):
    def __init__(self, pagina:ft.Page):
        super().__init__()
       
        self.pagina = pagina
        self.route="/adicionar_empresa"
        self.bgcolor="#DBDAD8"
        titulo = ft.Text(value="Adicione sua empresa", size=30, color="#354C6B")

        self.campo_nome = ft.TextField(label="Nome Usuário",border_color="#242323")
        self.campo_empresa = ft.TextField(label="Empresa",border_color="#242323")
        self.campo_telefone = ft.TextField(label="Telefone",border_color="#242323")
        self.campo_email = ft.TextField(label="Email",border_color="#242323")
        self.campo_data = ft.TextField(label="Data do ultimo contato",border_color="#242323")
                
        
        coluna_campos = ft.Column(
            spacing=15,
            controls=[self.campo_nome,
                      self.campo_empresa,
                      self.campo_telefone,
                      self.campo_email,
                      self.campo_data]
        )   

        container_campos = ft.Container(
            content=coluna_campos,
            bgcolor="#59769C",
            padding=25,
            border_radius=15,
            width=360
        )    
        botao_cadastrar = ft.Button(content="Criar",width=250, on_click=self.cadastrar)

        self.horizontal_alignment="center"
        self.vertical_alignment="center"

        self.controls=[titulo,container_campos,botao_cadastrar]

    def cadastrar(self):
        nome= self.campo_nome.value
        empresa = self.campo_empresa.value
        telefone= self.campo_telefone.value
        email = self.campo_email.value
        data = self.campo_data.value
        data_convertida= datetime.strptime( data, "%d/%m/%Y").date()
        resultado = Adicionarcliente().adicionar(nome, empresa, telefone, email, data_convertida)
        if resultado:
            self.pagina.show_dialog(ft.SnackBar(content=" Sucesso ao cadastrar",bgcolor="#1DA367"))

        else:
            self.pagina.show_dialog(ft.SnackBar(content=" Erro ao tentar cadastrar",bgcolor="#E43948"))