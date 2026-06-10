# Projeto_Sprint4
Projeto da Sprint 4 do MBA Tripleten

# Painel de Análise de Vendas de Carros

Este projeto consiste no desenvolvimento de um aplicativo web interativo de análise de dados, construído com o framework **Streamlit** e integrado à biblioteca de gráficos **Plotly Express**. O objetivo principal é fornecer uma ferramenta visual e prática para explorar um conjunto de dados contendo anúncios de vendas de veículos nos Estados Unidos (`vehicles_us.csv`).

## Sobre o Aplicativo
O aplicativo web serve como um painel analítico (dashboard) que permite a usuários, compradores e analistas investigar rapidamente tendências do mercado automotivo de forma visual e intuitiva, sem a necessidade de manipular linhas de código.
**URL app Render:** https://projeto-sprint4.onrender.com/

## Funcionalidades Principais
* **Visualização de Distribuição (Histograma)**: Através de um botão dinâmico, o usuário pode gerar um histograma interativo para analisar a distribuição da quilometragem (`odometer`) dos veículos anunciados.
* **Análise de Correlação (Gráfico de Dispersão)**: O painel oferece um gráfico de dispersão (*scatter plot*) que correlaciona o preço do veículo com a sua quilometragem, mapeando visualmente como a condição do carro (`condition`) afeta a depreciação do valor.

## Como Rodar o Projeto Localmente

1. **Clone o repositório:**
   ```bash
   git clone <URL_DO_SEU_REPOSITORIO>
   cd <NOME_DA_SUA_PASTA>
   ```

2. **Crie e ative o ambiente virtual Conda:**
   ```bash
   conda create --name PROJETO_SPRINT4 python=3.10 -y
   conda activate PROJETO_SPRINT4
   ```

3. **Instale as dependências listadas no requirements.txt:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Execute o aplicativo Streamlit:**
   ```bash
   streamlit run app.py
   ```

