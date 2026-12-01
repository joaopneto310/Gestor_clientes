from src.database.conexao import Conexao

class Adicionarcliente():
    def __init__(self):
        pass

    @staticmethod
    def adicionar( id_cliente: int, nome: str, empresa: str, telefone: str ,email: str , data_ultimo_contato: str) -> int:
        conexao, Cursor=Conexao().conectar()
        if not conexao:
            print("Erro ao conectar!")
            return None

        try:
            Cursor.execute(""" INSERT INTO tb_clientes (nome, empresa, telefone, email, data_ultimo_contato) VALUES(%s, %s, %s, %s, %s) """, [nome, empresa, telefone, email, data_ultimo_contato])
            id_cliente= Cursor.lastrowid
            conexao.commit()
            conexao.close()
            return id_cliente
        except Exception as e:
            print(f"ERRO: {e}")
            return None


    @staticmethod
    def excluir(id_cliente:int) -> bool:
        conexao,cursor = Conexao().conectar()

        if not Conexao:
            print("Erro ao conectar")
            return None

        try:
            cursor.execute("DELETE FROM tb_clientes WHERE id_cliente= %s;", [id_cliente])

            conexao.commit()
            conexao.close()
            return True

        except Exception as e:
            print(f"ERRO: {e}")
            return False


    @staticmethod
    def recuperar(id_cliente: int, nome:str, empresa:str, telefone:str, email: str, data_ultimo_contato: str) -> list:
        conexao, cursor = Conexao().conectar()
        try:
            cursor.execute("""
                        SELECT id_cliente, nome, empresa, telefone, email, data_ultimo_contato FROM tb_clientes WHERE id_cliente= %s;""",[id_cliente, nome, empresa, telefone, email, data_ultimo_contato])
            clientes = cursor.fetchall()
            conexao.close()
            return clientes
        except Exception as e:
            print(f"ERRR AO RECUPERAR: {e}")
            return None