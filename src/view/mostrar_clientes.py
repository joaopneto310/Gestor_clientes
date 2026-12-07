import flet as ft
from src.model.adicionar_clientes import Adicionarcliente
from src.model.login_clientes import Cliente


class MostrarClientes(ft.View):
    def __init__(self, pagina:ft.Page):
        super().__init__()
        self.pagina = pagina
        self.route="/mostrar"
        self.bgcolor="#DBDAD8"
        titulo = ft.Text(value="Clientes", size=18, color="#354C6B")


        self.vertical_alignment="CENTER"
        self.horizontal_alignment="CENTER"


        self.lista_clientes = []

        tabela_clientes= ft.DataTable(columns=[ft.DataColumn(label="Nome"),
                                       ft.DataColumn(label="Empresa"),
                                       ft.DataColumn(label="Telefone"),
                                        ft.DataColumn(label="Telefone"),
                                        ft.DataColumn(label="Email"),
                                        ft.DataColumn(label="Data ultimo contato")],
                                        rows= self.lista_clientes)
        
        self.atualizar_lista_clientes()
        self.controls=[titulo,tabela_clientes]

    def atualizar_lista_clientes(self):
        self.lista_clientes.clear()
        clientes = Adicionarcliente().recuperar()

        for cliente in clientes:
            id_cliente = str(cliente.get("id_cliente"))
            nome = str(cliente.get("nome"))
            empresa = str(cliente.get("empresa"))
            telefone = str(cliente.get("eelefone"))
            email = str(cliente.get("email"))
            data = str(cliente.get("data_ultimo_contato"))
            linha = ft.DataRow(
                cells=[
                    ft.DataCell(ft.Text(id_cliente)),
                    ft.DataCell(ft.Text(nome)),
                    ft.DataCell(ft.Text(empresa)),
                    ft.DataCell(ft.Text(telefone)),
                    ft.DataCell(ft.Text(email)),
                    ft.DataCell(ft.Text(data))
                    
                ]
            )
            self.lista_clientes.append(linha)


        self.pagina.update()