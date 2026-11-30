create database if not exists Gerenciamento_despesas;
use Gerenciamento_despesas;


CREATE TABLE if not exists Login (
 Nome CHAR(200) NOT NULL PRIMARY KEY,
 Empresa CHAR(200)
);

ALTER TABLE Login ADD CONSTRAINT PK_Login PRIMARY KEY (Nome);


CREATE TABLE  if not exists Tb_clientes (
 Id_cliente INT NOT NULL PRIMARY KEY  auto_increment,
 Nome CHAR(200) NOT NULL,
 Empresa VARCHAR(200),
 Telefone VARCHAR(10),
 Email VARCHAR(500),
 Data_ultimo_contato DATE
);

ALTER TABLE Tb_clientes ADD CONSTRAINT PK_Tb_clientes PRIMARY KEY (Id_cliente,Nome);


ALTER TABLE Tb_clientes ADD CONSTRAINT FK_Tb_clientes_0 FOREIGN KEY (Nome) REFERENCES Login (Nome);


