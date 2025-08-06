# 📊 Novos Gráficos de Criptomoedas

## Funcionalidades Adicionadas

### 🎯 Visão Geral
A aplicação agora inclui uma aba dedicada de **Gráficos** que permite visualizar dados históricos de criptomoedas de forma interativa.

### 📈 Tipos de Gráficos Disponíveis

1. **Gráfico de Linha** - Visualização temporal de preços
2. **Gráfico de Barras** - Comparação de valores
3. **Gráfico de Área** - Tendências com preenchimento visual

### 🔧 Funcionalidades

- **Períodos de Tempo**: 1, 7, 14, 30, 90, 180, 365 dias
- **Moedas Suportadas**: USD, BRL, EUR, GBP
- **Exportação**: PNG, JPG, PDF
- **Interatividade**: Zoom, pan, tooltips
- **Atualização em Tempo Real**: Dados do CoinGecko API

### 🚀 Como Usar

1. **Buscar uma Criptomoeda**:
   - Digite o nome ou símbolo (ex: "bitcoin", "ethereum")
   - Clique em "Buscar" ou pressione Enter

2. **Acessar Gráficos**:
   - Vá para a aba "Gráficos"
   - Digite o ID da criptomoeda (ex: "bitcoin")
   - Selecione o período desejado
   - Escolha o tipo de gráfico
   - Clique em "Plotar"

3. **Exportar Gráficos**:
   - Use o botão "Exportar" para salvar como imagem

### 📁 Arquivos Criados

- `services/chart_service.py` - Serviço de dados históricos
- `models/chart_data.py` - Modelos de dados para gráficos
- `ui/chart_view.py` - Interface de gráficos
- `services/crypto_client_extended.py` - API extendida

### 🛠️ Dependências

```bash
pip install matplotlib==3.8.2 pandas==2.1.4 numpy==1.26.2
```

### 🎨 Exemplos de Uso

```python
# Exemplo de uso do serviço de gráficos
from services.chart_service import ChartService

service = ChartService()
data = service.get_historical_data("bitcoin", days=30, vs_currency="usd")
```

### 📊 Visualizações Suportadas

- **Preço ao Longo do Tempo**
- **Volume de Negociação**
- **Capitalização de Mercado**
- **Comparação entre Criptomoedas**

### 🔍 IDs Suportados

Alguns IDs populares:
- bitcoin
- ethereum
- cardano
- solana
- polkadot
- chainlink
- litecoin

### ⚡ Performance

- Cache automático de dados
- Carregamento assíncrono
- Interface responsiva
- Otimização de memória

### 🐛 Solução de Problemas

**Erro: "Não foi possível obter dados históricos"**
- Verifique sua conexão com a internet
- Confirme se o ID da criptomoeda está correto
- Tente com um período menor (ex: 7 dias)

**Erro: "Módulo não encontrado"**
- Execute: `pip install -r requirements.txt`

### 🔄 Próximas Melhorias

- [ ] Gráfico de candlestick
- [ ] Indicadores técnicos (RSI, MACD)
- [ ] Comparação múltipla de criptos
- [ ] Alertas de preço
- [ ] Widgets personalizáveis
