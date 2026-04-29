# Dashboard Climático Global

## Descrição
Este é um pequeno projeto de visualização de dados que apresenta informações sobre condições climáticas ao redor do mundo. O dataset utilizado estará disponível [clicando aqui](https://www.kaggle.com/datasets/nelgiriyewithana/global-weather-repository).

## Tech Stack
- python 3.14
- plotly
- dash
- polars

## Checklist de Features
- [X] Visualização de KPIs
- [X] Dados climáticos globais em mapa (choropleth)
- [ ] Visualização de informações específicas por região
- [ ] Adaptação responsiva

## Como testar
Para executar o projeto localmente, basta clonar o projeto na sua máquina com `git clone`, abrir a pasta raíz no terminal e seguir as seguintes instruções de comando descritas abaixo:

### 1. Criar um ambiente virtual
```bash
python3 -m venv venv # your venv name
source venv/bin/activate
```

### 2. Instalar as dependências pré-configuradas
```bash
pip install -r requirements.txt
```

### 3. Executar o projeto
```bash
python3 .
```

Por padrão, o dashboard irá estar disponível em `http://localhost:8050` após a execução do projeto começar.