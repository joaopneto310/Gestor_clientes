import flet as ft
from datetime import datetime, date  # 1. Importar ferramentas de data
from src.model.adicionar_clientes import Adicionarcliente
from src.model.login_clientes import Cliente


class MostrarClientes(ft.View):
    def __init__(self, pagina: ft.Page):
        super().__init__()
        self.pagina = pagina
        self.route = "/mostrar"
        self.bgcolor = "#DBDAD8"
        titulo = ft.Text(value="Clientes", size=25, color="#354C6B")
        texto = ft.Text(value="Atenção: Registros em amarelo indicam clientes sem contato há mais de 30 dias.", size=18, color="#FFF3CD")

        self.vertical_alignment = "CENTER"
        self.horizontal_alignment = "CENTER"

        self.lista_clientes = []
        tabela_clientes = ft.DataTable(
            columns=[
                ft.DataColumn(label=ft.Text("ID")),
                ft.DataColumn(label=ft.Text("Nome Usuário")),
                ft.DataColumn(label=ft.Text("Empresa")),
                ft.DataColumn(label=ft.Text("Telefone")),
                ft.DataColumn(label=ft.Text("Email")),
                ft.DataColumn(label=ft.Text("Data último contato")),
                ft.DataColumn(label="excluir")
            ],
            rows=self.lista_clientes
        )

        self.atualizar_lista_clientes()
        self.controls = [titulo,texto,tabela_clientes]

    def atualizar_lista_clientes(self):
        self.lista_clientes.clear()
        nome_usuario = self.pagina.session.store.get("nome_usuario")  # <--- ADICIONE O .store
        clientes = Adicionarcliente().recuperar(nome_usuario)
        
        #Pega a data exata de hoje
        hoje = date.today()
        
        #Pega a data exata de hoje
        hoje = date.today()

        for cliente in clientes:
            id_cliente = str(cliente.get("id_cliente"))
            nome = str(cliente.get("nome"))
            empresa = str(cliente.get("empresa"))
            telefone = str(cliente.get("telefone"))
            email = str(cliente.get("email"))
            data_banco = cliente.get("data_ultimo_contato")
            data_str = str(data_banco)
            
           
            
            peso_fonte = None
            cor_linha = None

            if data_banco:
                # Se o banco devolver texto (ex: "2026-10-12"), converte para objeto date
                if isinstance(data_banco, str):
                    data_convertida = datetime.strptime(data_banco, "%Y-%m-%d").date()
                
                elif isinstance(data_banco, datetime):
                    data_convertida = data_banco.date()
                else:
                    data_convertida = data_banco

                # 4. Calcula a diferença de dias entre hoje e o último contato
                diferenca_dias = (hoje - data_convertida).days

                if diferenca_dias > 30:
                        cor_linha = "#FFF3CD"

             
                

            linha = ft.DataRow(
                color=cor_linha,
                cells=[
                    ft.DataCell(ft.Text(id_cliente)),
                    ft.DataCell(ft.Text(nome)),
                    ft.DataCell(ft.Text(empresa)),
                    ft.DataCell(ft.Text(telefone)),
                    ft.DataCell(ft.Text(email)),
                    # 5. Aplica a cor e o negrito apenas na célula da data
                    ft.DataCell(
                        ft.Text(
                            value=data_str,
                            
                            weight=peso_fonte
                        )
                    ),
                    ft.DataCell(ft.IconButton(icon=ft.Icons.DELETE,key=id_cliente,on_click=self.excluir_cliente))
                ]
            )
            self.lista_clientes.append(linha)

        self.pagina.update()


    def excluir_cliente(self,botao):
        id_cliente = botao.control.key
        Adicionarcliente().excluir(id_cliente)
        self.atualizar_lista_clientes()