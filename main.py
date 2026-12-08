import flet as ft

from src.view.adicionar_login import CadastroCliente
from src.view.login import LoginClientes
from src.view.mostrar_clientes import MostrarClientes
from src.view.tela_principal import TelaPrincipal
from src.view.adicionar_empresa import AdicionarEmpresa




def main(pagina:ft.Page):

    def navegacao(componente):
        item_clicado=componente.control.selected_index
        if item_clicado == 0:
            pagina.navigate("/login")

        elif item_clicado == 1:
            pagina.navigate("/adicionar_empresa")

        elif item_clicado == 2:
            pagina.navigate("/mostrar")


        elif item_clicado == 3:
            pagina.navigate("/tela_principal")

       

    barra_navegacao = ft.NavigationBar(destinations=[
        ft.NavigationBarDestination(icon=ft.Icons.CO_PRESENT_ROUNDED,label="Voltar"),
        ft.NavigationBarDestination(icon=ft.Icons.BUSINESS_SHARP,label="Cadastre sua empresa"),
        ft.NavigationBarDestination(icon= ft.Icons.BOY_OUTLINED,label="Clientes"),
      
    
       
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
            tela_mostrar_clientes.navigation_bar = barra_navegacao
            pagina.views.append(tela_mostrar_clientes)

        elif pagina.route =="/tela_principal":
            tela_principal = TelaPrincipal(pagina)
            tela_principal.navigation_bar = barra_navegacao
            pagina.views.append(tela_principal)


        elif pagina.route =="/adicionar_empresa":
            tela_adicionar_empresa = AdicionarEmpresa(pagina)
            tela_adicionar_empresa.navigation_bar = barra_navegacao
            pagina.views.append(tela_adicionar_empresa)


       


        




        pagina.update()



    pagina.on_route_change= roteamento
    roteamento()


    pagina.navigate("/login")
    
    



ft.run(main)