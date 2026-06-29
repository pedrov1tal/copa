# Copa do Mundo 2026 - Cadastro de Apostas

Aplicação CLI em Python para cadastrar apostas de qual seleção será campeã da Copa do Mundo 2026.

## Funcionalidades

- Incluir aposta
- Listar apostas ordenadas por nome
- Alterar aposta
- Excluir aposta
- Simular resultado da seleção campeã
- Exibir dados em tabelas usando `rich`

## Requisitos

- Python 3.10+
- PostgreSQL
- Dependências em `requirements.txt`

## Configuração do banco

Você pode conectar usando variáveis de ambiente individuais ou o `DATABASE_URL` do Neon.

### Opção 1: `DATABASE_URL` (recomendada para Neon)

Defina a variável de ambiente `DATABASE_URL` com a string de conexão fornecida pelo Neon.

Exemplo:

```powershell
$env:DATABASE_URL = "postgres://user:senha@host:5432/nome_do_banco"
```

### Opção 2: variáveis separadas

Defina as variáveis de ambiente:

- `DB_HOST`
- `DB_PORT`
- `DB_NAME`
- `DB_USER`
- `DB_PASSWORD`

Exemplo:

```powershell
$env:DB_HOST = "seu-host.neon.tech"
$env:DB_PORT = "5432"
$env:DB_NAME = "copa2026"
$env:DB_USER = "seu_usuario"
$env:DB_PASSWORD = "sua_senha"
```

## Instalação

```powershell
python -m pip install -r requirements.txt
```

## Uso

```powershell
python main.py
```
