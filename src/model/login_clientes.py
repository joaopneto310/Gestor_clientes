from src.database.conexao import Conexao

class Cliente():
    pass



    @staticmethod
    def cadastrar(Nome: str, senha: str)-> bool:
        conexao,cursor = Conexao().conectar()

        if conexao ==None:
            print("Erro ao tentar conectar!")
            return False
        try:
            cursor.execute(""" INSERT INTO Login(Nome,Senha)
                                VALUES(%s, %s)""",
                                [Nome,senha])


            conexao.commit()
            conexao.close()
            return True

        except Exception as e:
            print(f"ERRO ao inserir: {e}")
            return False

    @staticmethod
    def verificar(Nome: str, Senha: str)-> dict:
        conexao, cursor = Conexao().conectar()
        if conexao == None:
            print("Erro ao tentar conectar!")
            return{}



        cursor.execute("""
        SELECT * FROM b_clientes
        WHERE Nome = %s
        AND Senha = %s;""",
        [Nome, Senha])

        resultado= cursor.fetchone()

        conexao.close()

        return resultado