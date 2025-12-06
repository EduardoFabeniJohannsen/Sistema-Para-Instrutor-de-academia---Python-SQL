CREATE DATABASE academia_m3;

USE academia_m3;

CREATE TABLE plano (
    id_plano INT AUTO_INCREMENT PRIMARY KEY,
    nome_plano VARCHAR(100),
    valor DECIMAL(10,2),
    duracao_meses INT
);

CREATE TABLE aluno (
    id_aluno INT AUTO_INCREMENT PRIMARY KEY,
    nome VARCHAR(100),
    cpf VARCHAR(20),
    telefone VARCHAR(20),
    email VARCHAR(100),
    data_nascimento DATE,
    id_plano INT,
    FOREIGN KEY (id_plano) REFERENCES plano(id_plano)
);

CREATE TABLE treino (
    id_treino INT AUTO_INCREMENT PRIMARY KEY,
    id_aluno INT,
    descricao TEXT,
    data_inicio DATE,
    FOREIGN KEY (id_aluno) REFERENCES aluno(id_aluno)
);

CREATE TABLE presenca (
    id_presenca INT AUTO_INCREMENT PRIMARY KEY,
    id_aluno INT,
    data_hora DATETIME,
    FOREIGN KEY (id_aluno) REFERENCES aluno(id_aluno)
);