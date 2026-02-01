# 📚 Skoob Want To Read Exporter

Script em Python para extrair os livros de **qualquer estante do Skoob** (quero ler, lendo, lidos, abandonados, etc) e salvar em arquivos CSV.

O login é feito manualmente apenas uma vez, usando Playwright.  
Depois disso, a sessão é reutilizada automaticamente via `storage_state`.

---

## 🚀 Funcionalidades

- Login manual seguro (sem armazenar senha)
- Extração automática de todas as páginas da estante
- Suporte a múltiplas estantes do Skoob
- Exporta para CSV:
  - Título
  - Autor
  - Número de páginas
  - URL da capa
  - Status
- Interface de linha de comando (CLI)
- Configuração via `.env`

---

## 📦 Requisitos

- Python 3.9+
- Playwright

---

## 🔧 Instalação

```bash
git clone https://github.com/seu-usuario/skoob-want-to-read-exporter
cd skoob-want-to-read-exporter

pip install -r requirements.txt
playwright install
```

---

## ⚙️ Configuração

Crie um arquivo `.env` baseado no `.env.example`:

```env
SKOOB_USER_ID=SEU_USER_ID
SKOOB_STATE_FILE=skoob_state.json
HEADLESS=false
BASE_URL=https://www.skoob.com.br
```

### 🔎 Onde encontrar o `SKOOB_USER_ID`?

Acesse seu perfil no Skoob.  
O ID aparece na URL, por exemplo:

```
https://www.skoob.com.br/user/67bd197270c4abc337cae6ac
```

Nesse caso:

```env
SKOOB_USER_ID=67bd197270c4abc337cae6ac
```

---

## 🔐 Primeiro passo: login

Antes de extrair qualquer estante, é necessário autenticar a sessão.

```bash
python login.py
```

- Um navegador será aberto
- Faça login normalmente no Skoob
- Vá até qualquer estante (ex: "Quero ler")
- Volte ao terminal e pressione **ENTER**

Isso irá gerar o arquivo `skoob_state.json`, usado nas próximas execuções.

---

## 🧰 Uso da CLI

A extração das estantes é feita via linha de comando.

### 📖 Estantes disponíveis

| Estante          | Argumento CLI  |
|------------------|----------------|
| Todos            | `all`          |
| Quero ler        | `want_to_read` |
| Lendo            | `reading`      |
| Lidos            | `read`         |
| Abandonados      | `abandoned`    |
| Relendo          | `rereading`    |
| Favoritos        | `favorited`    |
| Desejados        | `desired`      |
| Avaliados        | `rated`        |
| Resenhado        | `reviewed`     |
| Tenho            | `owned`        |
| Emprestei        | `lent`         |
| Meta de leitura  | `reading_goal` |
| Ebook / Digital  | `ebook`        |
| AudioBook        | `audiobook`    |

---

### ▶️ Comandos básicos

Extrair estante **Quero Ler**:

```bash
python extract_books.py --shelf want_to_read
```

Extrair livros **Lidos**:

```bash
python extract_books.py --shelf read
```

Extrair **Lendo** com nome personalizado de arquivo:

```bash
python extract_books.py --shelf reading --output lendo.csv
```

Se o `--output` não for informado, o arquivo será gerado automaticamente:

```text
skoob_<nome_da_estante>.csv
```

Exemplo:

```text
skoob_read.csv
skoob_want_to_read.csv
```

---

## 📂 Arquivos gerados

- `skoob_state.json`  
  Sessão autenticada do navegador (não versionar)

- `skoob_<estante>.csv`  
  Arquivo com os livros extraídos

---

## ⚠️ Observações importantes

- O script depende da estrutura HTML atual do Skoob
- Mudanças no site podem exigir ajustes nos seletores
- Uso recomendado para fins pessoais e educacionais

---

## 🛠️ Tecnologias utilizadas

- Python
- Playwright
- argparse
- python-dotenv

---

## ✨ Possíveis melhorias futuras

- Exportar em JSON
- Filtros por número de páginas ou autor
- Criar pacote instalável via pip

---

Se algo quebrar ou melhorar, PRs são bem-vindos 📖🐍