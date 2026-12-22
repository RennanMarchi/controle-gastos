# 💰 Controle de Gastos

Aplicação de linha de comando em **Python** para registrar e acompanhar gastos pessoais. Os dados ficam salvos em um arquivo JSON, então nada se perde ao fechar o programa.

Projeto feito para praticar lógica de programação, manipulação de arquivos, tratamento de erros e versionamento com Git.

## ✨ Funcionalidades

- **Adicionar gastos** com descrição, valor e categoria
- **Listar gastos** de forma numerada
- **Ver o total geral** gasto
- **Ver o total por categoria** (Alimentação, Transporte etc.)
- **Remover gastos** escolhendo o número na lista
- **Persistência de dados** em arquivo `gastos.json`
- **Validação de entradas**: descrição vazia, valores inválidos ou negativos e vírgula como separador decimal (`12,50`)

## 🖥️ Exemplo de uso

```
1 - Adicionar gasto
2 - Listar gastos
3 - Ver total
4 - Total por categoria
5 - Remover gasto
0 - Sair
Escolha: 2

1. Mercado - Alimentação - R$ 85.50
2. Lanche - Alimentação - R$ 20.00
3. Ônibus - Transporte - R$ 12.00
```

```
Escolha: 4

Alimentação: R$ 105.50
Transporte: R$ 12.00
```

## 🚀 Como executar

**Pré-requisito:** [Python 3.8+](https://www.python.org/downloads/) instalado. Não há bibliotecas externas para instalar.

```bash
# 1. Clone o repositório
git clone https://github.com/SEU-USUARIO/NOME-DO-REPOSITORIO.git

# 2. Entre na pasta do projeto
cd NOME-DO-REPOSITORIO

# 3. Execute o programa
python main.py
```

> No Linux/Mac, se `python` não funcionar, use `python3 main.py`. No Windows, tente `py main.py`.

## 📁 Estrutura do projeto

```
.
├── main.py        # Código principal (menu e funções)
├── gastos.json    # Dados salvos (criado automaticamente)
└── README.md      # Documentação
```

## 🧠 O que pratiquei neste projeto

- Estruturas de dados: listas e dicionários
- Funções e organização do código
- Leitura e escrita de arquivos JSON
- Tratamento de erros com `try/except`
- Validação de entrada do usuário
- Git e GitHub: commits pequenos, com mensagens claras

## 🛣️ Próximos passos

- [ ] Separar o código em módulos (armazenamento e menu)
- [ ] Editar um gasto já cadastrado
- [ ] Registrar a data de cada gasto e filtrar por mês
- [ ] Adicionar testes automatizados com Pytest
- [ ] Evoluir para uma API com FastAPI e banco de dados

## 👤 Autor

**Rennan Guilherme Marchi**
Estudante de Engenharia de Software

- LinkedIn:(https://www.linkedin.com/in/rennan-marchi-67184b355/)
- GitHub:(https://github.com/RennanMarchi)
