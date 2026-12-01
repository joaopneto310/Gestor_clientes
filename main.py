import flet as ft

from src.view.adicionar_login import CadastroCliente
from src.view.login import LoginClientes
from src.view.mostrar_clientes import MostrarClientes
from src.view.tela_principal import TelaPrincipal



def main(pagina:ft.Page):

    def navegacao(componente):
        item_clicado=componente.control.selected_index
        if item_clicado == 0:
            pagina.navigate("/login")

        elif item_clicado == 1:
            pagina.navigate("/adicionar")

        elif item_clicado == 2:
            pagina.navigate("/mostrar")

        elif item_clicado == 3:
            pagina.navigate("/tela_principal")

    barra_navegacao = ft.NavigationBar(destinations=[
        ft.NavigationBarDestination(icon=ft.Icons.ADD_CARD_OUTLINED,label="Categoria"),
        ft.NavigationBarDestination(icon=ft.Icons.ADD_CARD_OUTLINED,label="Categoria"),
        ft.NavigationBarDestination(icon=ft.Icons.ADD_CARD_OUTLINED,label="Categoria"),
        ft.NavigationBarDestination(icon=ft.Icons.ADD_CARD_OUTLINED,label="Categoria")
    ], on_change=navegacao
    )



    def roteamento(e=None):
        pagina.views.clear()

        if pagina.route =="/login":
            tela_login_cliente = LoginClientes(pagina)
            pagina.views.append(tela_login_cliente)

        elif pagina.route =="/adicionar":
            tela_cadastro_cliente = CadastroCliente(pagina)
            pagina.views.append(tela_cadastro_cliente)


        elif pagina.route =="/mostrar":
            tela_mostrar_clientes = MostrarClientes(pagina)
            pagina.views.append(tela_mostrar_clientes)

        elif pagina.route =="/tela_principal":
            tela_principal = TelaPrincipal(pagina)
            pagina.views.append(tela_principal)


        




        pagina.update()



    pagina.on_route_change= roteamento
    roteamento()


    pagina.navigate("/login")
    
    



ft.run(main)