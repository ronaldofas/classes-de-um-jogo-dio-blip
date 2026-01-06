# Projeto Jogo de Aventura - Classes de um Jogo

Este projeto implementa uma classe genérica `Hero` que representa um herói em uma aventura, capaz de realizar ataques baseados em seu tipo.

## 📋 Pré-requisitos

- Python 3.x instalado.

## 🚀 Como executar

1.  Clone o repositório ou baixe os arquivos.
2.  Navegue até a pasta raiz do projeto.
3.  Execute o arquivo `src/main.py`:

```bash
python3 main.py
```

## 📂 Estrutura do Projeto

A estrutura de pastas do projeto é organizada da seguinte forma:

```
classes-de-um-jogo-dio-blip/
├── README.md           # Documentação do projeto
├── main.py             # Script principal para execução e teste
└── src/                # Código fonte
    └── hero.py         # Classe Hero
```

## 🛠️ Tecnologias

- **Linguagem**: Python
- **Paradigmas**: Orientação a Objetos

## 📝 Detalhes da Implementação

A classe `Hero` possui as seguintes propriedades:
- `nome`: Nome do herói.
- `idade`: Idade do herói.
- `tipo`: Tipo do herói (ex: mago, guerreiro, monge, ninja).

E o método `atacar()`, que exibe uma mensagem personalizada:
- Mago -> "usou magia"
- Guerreiro -> "usou espada"
- Monge -> "usou artes marciais"
- Ninja -> "usou shuriken"
