# 📡 Delegacia 5.0 - Documentação da API

Esta documentação descreve todos os endpoints disponíveis na API REST do sistema Delegacia 5.0.

---

## Base URL

```
http://localhost:5000
```

---

## Endpoints

### 1. Página Principal

**GET** `/`

Retorna a página HTML principal da aplicação.

**Response**: HTML

---

### 2. Predição de Crimes

**POST** `/api/predict`

Realiza predição de risco e probabilidade de crimes com base nos filtros fornecidos.

#### Request

**Headers**:
```
Content-Type: application/json
```

**Body** (JSON):
```json
{
  "cidade": "string (obrigatório)",
  "bairro": "string (opcional)",
  "crimes": ["array de strings (opcional)"],
  "data": "string YYYY-MM-DD (opcional)",
  "dia_semana": "string (opcional)",
  "hora": "integer 0-23 (opcional)"
}
```

#### Parâmetros

| Campo | Tipo | Obrigatório | Descrição |
|-------|------|-------------|-----------|
| `cidade` | string | ✅ Sim | Nome da cidade (Recife, Olinda ou Jaboatão dos Guararapes) |
| `bairro` | string | ❌ Não | Nome do bairro. Se não fornecido, usa o primeiro bairro da cidade |
| `crimes` | array | ❌ Não | Lista de tipos de crime. Se vazio, analisa todos os crimes |
| `data` | string | ❌ Não | Data no formato YYYY-MM-DD |
| `dia_semana` | string | ❌ Não | Dia da semana (Segunda-feira, Terça-feira, etc.) |
| `hora` | integer | ❌ Não | Hora do dia (0-23). Default: 12 |

#### Response Success (200)

```json
{
  "success": true,
  "filtros": {
    "cidade": "Recife",
    "bairro": "Boa Viagem",
    "dia_semana": "Sábado",
    "hora": 20,
    "mes": 11
  },
  "resultados": [
    {
      "crime": "Roubo",
      "risco": "Médio",
      "probabilidade": 59.0,
      "quantidade_estimada": 2.71
    },
    {
      "crime": "Furto",
      "risco": "Alto",
      "probabilidade": 75.5,
      "quantidade_estimada": 3.2
    }
  ],
  "total_crimes_analisados": 2
}
```

#### Response Error (400)

```json
{
  "error": "Cidade é obrigatória"
}
```

#### Response Error (500)

```json
{
  "success": false,
  "error": "Mensagem de erro detalhada"
}
```

#### Exemplos de Uso

**Exemplo 1**: Análise de todos os crimes em Recife

```bash
curl -X POST http://localhost:5000/api/predict \
  -H "Content-Type: application/json" \
  -d '{
    "cidade": "Recife",
    "hora": 20
  }'
```

**Exemplo 2**: Análise de crimes específicos em bairro

```bash
curl -X POST http://localhost:5000/api/predict \
  -H "Content-Type: application/json" \
  -d '{
    "cidade": "Olinda",
    "bairro": "Casa Caiada",
    "crimes": ["Roubo", "Furto"],
    "dia_semana": "Sábado",
    "hora": 22
  }'
```

**Exemplo 3**: Análise com data específica

```bash
curl -X POST http://localhost:5000/api/predict \
  -H "Content-Type: application/json" \
  -d '{
    "cidade": "Jaboatão dos Guararapes",
    "bairro": "Piedade",
    "data": "2024-12-25",
    "hora": 18
  }'
```

---

### 3. Listar Bairros por Cidade

**GET** `/api/bairros/<cidade>`

Retorna a lista de bairros de uma cidade específica.

#### Parâmetros de URL

| Campo | Tipo | Descrição |
|-------|------|-----------|
| `cidade` | string | Nome da cidade (URL encoded) |

#### Response Success (200)

```json
[
  "Aflitos",
  "Afogados",
  "Areias",
  "Boa Viagem",
  "Boa Vista",
  "Casa Forte",
  "Caxangá",
  "Centro",
  "Coelhos"
]
```

#### Exemplo de Uso

```bash
curl http://localhost:5000/api/bairros/Recife
```

---

### 4. Estatísticas Gerais

**GET** `/api/stats`

Retorna estatísticas gerais do dataset de crimes.

#### Response Success (200)

```json
{
  "total_registros": 5000,
  "total_cidades": 3,
  "total_bairros": 52,
  "total_tipos_crime": 9,
  "periodo": {
    "inicio": "2023-01-01",
    "fim": "2024-12-31"
  },
  "crimes_mais_comuns": {
    "Furto": 1275,
    "Roubo": 1007,
    "Furto de veículo": 580,
    "Invasão de propriedade": 501,
    "Lesão corporal": 463
  }
}
```

#### Exemplo de Uso

```bash
curl http://localhost:5000/api/stats
```

---

## Tipos de Crime Disponíveis

- Latrocínio
- Tráfico
- Homicídio
- Furto de veículo
- Furto
- Invasão de propriedade
- Estupro
- Roubo
- Lesão corporal

---

## Cidades e Bairros

### Recife (28 bairros)
Aflitos, Afogados, Areias, Boa Viagem, Boa Vista, Casa Forte, Caxangá, Centro, Coelhos, Cordeiro, Encruzilhada, Engenho do Meio, Estância, Graças, Ibura, Ilha do Leite, Imbiribeira, Jardim São Paulo, Madalena, Parnamirim, Pina, Sancho, Santo Antônio, São José, Tejipió, Torre, Totó, Varzea

### Olinda (12 bairros)
Águas Compridas, Alto da Sé, Bairro Novo, Casa Caiada, Fragoso, Jardim Atlântico, Ouro Preto, Peixinhos, Rio Doce, Sapucaia, Sítio Novo, Varadouro

### Jaboatão dos Guararapes (12 bairros)
Barra de Jangada, Candeias, Cavaleiro, Comportas, Curado, Guararapes, Jardim Jordão, Muribeca, Piedade, Prazeres, Sucupira, Vila Rica

---

## Níveis de Risco

A classificação de risco é baseada na probabilidade predita:

| Nível | Probabilidade | Cor |
|-------|---------------|-----|
| **Baixo** | 0% - 20% | 🟢 Verde |
| **Médio** | 21% - 55% | 🟡 Amarelo |
| **Alto** | 56% - 100% | 🔴 Vermelho |

---

## Códigos de Status HTTP

| Código | Descrição |
|--------|-----------|
| 200 | Sucesso |
| 400 | Requisição inválida (parâmetros faltando ou incorretos) |
| 500 | Erro interno do servidor |

---

## Tratamento de Erros

Todos os erros retornam um objeto JSON com a chave `error`:

```json
{
  "error": "Descrição do erro"
}
```

Ou para o endpoint `/api/predict`:

```json
{
  "success": false,
  "error": "Descrição do erro"
}
```

---

## Rate Limiting

Atualmente não há limitação de taxa (rate limiting) implementada. Para uso em produção, recomenda-se implementar rate limiting para prevenir abuso da API.

---

## Autenticação

A API atual não requer autenticação. Para uso em produção, recomenda-se implementar autenticação via tokens (JWT) ou API keys.

---

## CORS

CORS (Cross-Origin Resource Sharing) não está configurado por padrão. Para permitir requisições de outros domínios, adicione:

```python
from flask_cors import CORS
CORS(app)
```

---

## Versionamento

Versão atual: **1.0.0**

Para futuras versões, recomenda-se incluir o número da versão na URL:
- `/api/v1/predict`
- `/api/v2/predict`

---

## Exemplos de Integração

### JavaScript (Fetch API)

```javascript
async function preverCrimes() {
  const response = await fetch('http://localhost:5000/api/predict', {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json'
    },
    body: JSON.stringify({
      cidade: 'Recife',
      bairro: 'Boa Viagem',
      crimes: ['Roubo'],
      hora: 20
    })
  });
  
  const data = await response.json();
  console.log(data);
}
```

### Python (requests)

```python
import requests

url = 'http://localhost:5000/api/predict'
payload = {
    'cidade': 'Recife',
    'bairro': 'Boa Viagem',
    'crimes': ['Roubo'],
    'hora': 20
}

response = requests.post(url, json=payload)
data = response.json()
print(data)
```

### cURL

```bash
curl -X POST http://localhost:5000/api/predict \
  -H "Content-Type: application/json" \
  -d '{
    "cidade": "Recife",
    "bairro": "Boa Viagem",
    "crimes": ["Roubo"],
    "hora": 20
  }'
```

---

## Notas Importantes

1. **Dados Simulados**: Os dados utilizados são simulados para demonstração
2. **Ambiente de Desenvolvimento**: O servidor Flask está em modo debug
3. **Produção**: Para produção, use um servidor WSGI como Gunicorn ou uWSGI
4. **Segurança**: Implemente HTTPS, autenticação e validação de entrada em produção

---

<div align="center">
  <strong>📡 Delegacia 5.0 API - Documentação v1.0.0</strong>
</div>
