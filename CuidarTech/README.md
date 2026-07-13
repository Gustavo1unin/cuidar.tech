# CuidarTech

## Objetivo do projeto

CuidarTech é uma aplicação web acadêmica para gestão de uma instituição de acolhimento de idosos. O sistema organiza informações dos residentes, cuidadores, medicamentos, atividades e visitas para uma demonstração funcional.

## Tecnologias utilizadas

- Python 3
- Flask
- Flask-SQLAlchemy
- SQLite
- HTML
- CSS
- Bootstrap

## Estrutura do projeto

```
CuidarTech/
├── app.py
├── config.py
├── database.db
├── requirements.txt
├── README.md
├── models/
├── routes/
├── static/
└── templates/
```

## Instalação

1. Abra o terminal na pasta do projeto:
   ```bash
   cd /home/tavin/Desktop/cuidar.tech/CuidarTech
   ```
2. Crie e ative o ambiente virtual:
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```
3. Instale as dependências:
   ```bash
   pip install -r requirements.txt
   ```

## Executando o sistema

1. Execute o aplicativo:
   ```bash
   python3 app.py
   ```
2. Acesse no navegador:
   ```
   http://127.0.0.1:5000
   ```

## Funcionalidades

- Dashboard com contadores de idosos, cuidadores, medicamentos, atividades e visitas.
- Cadastro completo de idosos com edição, exclusão e pesquisa por nome.
- Cadastro completo de cuidadores com edição e exclusão.
- Controle de medicamentos com cadastro, listagem e exclusão.
- Registro de atividades com listagem.
- Registro de visitas com listagem.
- Interface responsiva com Bootstrap.

## Dados de demonstração

O banco de dados é criado automaticamente na primeira execução e já inclui alguns idosos, cuidadores, medicamentos, atividades e visitas.

## Publicação no GitHub

1. Inicialize o repositório:
   ```bash
   git init
   git add .
   git commit -m "Primeira versão do CuidarTech"
   ```
2. Crie o repositório no GitHub e envie:
   ```bash
   git remote add origin https://github.com/seuusuario/CuidarTech.git
   git branch -M main
   git push -u origin main
   ```

Substitua `seuusuario` pelo seu nome de usuário no GitHub.
