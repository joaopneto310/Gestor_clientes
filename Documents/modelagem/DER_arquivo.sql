create database if not exists Gerenciamento_clientes;
use Gerenciamento_clientes;


CREATE TABLE if not exists Login (
 Nome CHAR(200) NOT NULL PRIMARY KEY,
 Senha CHAR(200)
);



CREATE TABLE  if not exists Tb_clientes (
 Id_cliente INT NOT NULL PRIMARY KEY  auto_increment,
 Nome CHAR(200) NOT NULL,
 Empresa VARCHAR(200),
 Telefone VARCHAR(20),
 Email VARCHAR(500),
 Data_ultimo_contato DATE
);



ALTER TABLE Tb_clientes ADD CONSTRAINT FK_Tb_clientes_0 FOREIGN KEY (Nome) REFERENCES Login (Nome);


