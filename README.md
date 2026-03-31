# Sistema de Busca de Livros por Número de Identificação

## Autor

Glenda Ellen

## Disciplina

Algoritmos e Estruturas de Dados

---

## Descrição do Projeto

Este projeto apresenta a implementação de um algoritmo eficiente para armazenamento e busca de livros em uma biblioteca digital utilizando o número de identificação único (ID) como chave de acesso.

Cada livro possui:

- Título
- Autor
- Número de identificação único

---

## Problema Proposto

O objetivo do projeto é desenvolver um algoritmo eficiente capaz de recuperar rapidamente informações de livros armazenados em uma biblioteca digital utilizando seu identificador único.

---

## Estrutura de Dados Utilizada

Foi utilizada a estrutura:

Tabela Hash (Dictionary em Python)

Essa estrutura permite armazenar dados no formato:

ID → Livro

---

## Justificativa da Escolha

A tabela hash foi escolhida porque apresenta excelente desempenho:

Inserção → O(1)
Busca → O(1)

Como cada livro possui um identificador único, é possível realizar acesso direto aos dados armazenados.

---

## Funcionamento do Algoritmo

O algoritmo realiza:

1. Armazenamento do livro utilizando ID como chave
2. Busca direta pelo ID informado
3. Retorno do objeto encontrado
4. Caso não exista, retorna mensagem informando ausência

---

## Exemplo de Execução

Entrada:

ID = 2

Saída:

Título: Casas Estranhas
Autor: Uketsu

---

## Complexidade Computacional

Inserção → O(1)  
Busca → O(1)

---

## Tecnologias Utilizadas

Python  
Tabela Hash  
Programação Orientada a Objetos

---

## Estrutura do Projeto
