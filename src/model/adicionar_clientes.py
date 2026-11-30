from src.database.conexao import Conexao

class Adcionar_clientes:
    def __init__(self):
        pass

    @staticmethod
    def adcionar( id_clientes: int, nome: str, empresa: str, telefone: str ,email: str , data_ultimo_contato: str) -> int:
        conexao, Cursor=Conexao().conectar()
        if not conexao:
            print("Erro ao conectar!")
            return None

        try:
            Cursor.execute(""" INSERT INTO tb_clientes ( id_clientes, nome, empresa, telefone, email, data_ultimo_contato) VALUES(%s, %s, %s, %s, %s, %s) """, [id_clientes, nome, empresa, telefone, email, data_ultimo_contato])
            id_clientes= Cursor.lastrowid
            conexao.commit()
            conexao.close()
            return id_clientes
        except Exception as e: