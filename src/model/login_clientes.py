from src.database.conexao import Conexao

class Cliente():
    pass


    @staticmethod
    def verificar(Nome: str, Empresa: str)-> dict:
        conexao, cursor = Conexao().conectar()
        if conexao == None:
            print("Erro ao tentar conectar!")
            return{}



        cursor.execute("""
        SELECT * FROM b_clientes
        WHERE Nome = %s
        AND Empresa = %s;""",
        [Nome, Empresa])

        resultado= cursor.fetchone()

        conexao.close()

        return resultado