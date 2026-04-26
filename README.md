# 💰 Gestão de Gastos e Ganhos para Casais

Aplicação web desenvolvida para auxiliar **casais no controle financeiro**, permitindo o registro e a análise de **gastos e ganhos individuais e conjuntos**.

A aplicação ajuda a identificar:
- Quais despesas são **divididas**
- Quais despesas são **individuais**
- Em quais categorias o casal mais gasta
- Quais meses concentram os maiores gastos

---

## 🚀 Funcionalidades

### 👥 Controle por Responsável
- Lançamento de gastos e ganhos por pessoa
- Identificação clara de despesas:
  - Individuais
  - Compartilhadas

### 🧾 Registro de Transações
Cada lançamento possui:
- Responsável
- Descrição
- Valor
- Categoria
- Tipo (gasto ou ganho)
- Data personalizada

### 🗂️ Categorias de Gastos
Classificação dos lançamentos por categorias, como:
- 🍔 iFood
- 🚕 Uber
- 🏠 Casa
- 📚 Estudo
- 📦 Outros

### 📊 Visualização em Gráficos
- Gráficos para análise dos gastos por categoria
- Comparação entre gastos individuais e conjuntos
- Visualização clara para apoio à tomada de decisões financeiras

### 📅 Filtro por Período
- Consulta de transações por intervalo de datas
- Análise mensal de gastos
- Identificação de meses com maior consumo

### 🗑️ Gerenciamento de Lançamentos
- Exclusão de transações registradas
- Atualização dinâmica dos dados exibidos

---

## 🛠️ Tecnologias Utilizadas

### Backend
- **Python**
- **Flask**
- **Flask-CORS**
- **SQLite3**

### Frontend
- **HTML**
- **CSS**
- **JavaScript**
- **Gráficos (ex: Chart.js)**

---

## 🗄️ Banco de Dados

Banco de dados local utilizando **SQLite**, com a tabela:

### `transacoes`
| Campo       | Tipo    | Descrição |
|------------|--------|-----------|
| id         | INTEGER | Identificador único |
| responsavel| TEXT    | Pessoa responsável pelo lançamento |
| descricao  | TEXT    | Descrição da transação |
| valor      | REAL    | Valor do gasto ou ganho |
| categoria  | TEXT    | Categoria da transação |
| tipo       | TEXT    | `gasto` ou `ganho` |
| data_hora  | TEXT    | Data do lançamento |

---

## 🌐 API REST

### 🔹 Listar transações
