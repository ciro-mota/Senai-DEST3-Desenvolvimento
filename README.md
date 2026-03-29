# Descubra Salvador - Site de Turismo

Projetado com Django do SENAI Lauro de Freitas do curso de Desenvolvimento de Sistemas, criado como objetivo para as atividades:

- SA 2: Agência de Turismo. 
- SA 3: Computação em nuvem.

Este projeto foi desenvolvido em um sistema Linux, algumas instruções podem ser diferentes para serem rodadas nos sistemas Windows.

## Como rodar

```bash
# 1. Instalar o uv
curl -LsSf https://astral.sh/uv/install.sh | sh

# ou
pip install uv

# 2. Instalar dependências contidas no arquivo `pyproject.toml`.
uv sync

# 3. Verificar Lint
uv run ruff check

# 4. Rodar o servidor com o ambiente do uv
uv run python manage.py runserver

# ou
python manage.py runserver

# 5. Acessar no navegador
http://127.0.0.1:8000/
```

### Rodar com Docker

```bash
# Build e subida do container
docker compose up --build

# Em background
docker compose up --build -d

# Parar serviços
docker compose down
```

## Estrutura

```
descubra-salvador/
├── .github/
│   └── workflows/
│       └── ci-cd.yml
├── turismo/
│   ├── static/
│   ├── templates/
│   ├── urls.py
│   └── views.py
├── turismo_site/
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── Dockerfile
├── docker-compose.yml
├── manage.py
├── pyproject.toml
└── README.md
```

## CI/CD

O workflow em `.github/workflows/ci-cd.yml` executa:

1. Instalação de dependências com `uv`.
2. Validação de código com `ruff`.
3. Checagem da aplicação com `python manage.py check`.
4. Build da imagem Docker.
5. Publicação da imagem no GitHub Container Registry (GHCR) em push para `main`.

Tags publicadas:

- `ghcr.io/<owner>/descubra-salvador:latest`
- `ghcr.io/<owner>/descubra-salvador:<sha-do-commit>`

## Páginas

| URL       | Template         | Descrição                          |
|-----------|------------------|------------------------------------|
| `/`       | `index.html`     | Página principal com atrações      |
| `/sobre/` | `sobre.html`     | Sobre o projeto                    |
| `/contato/` | `contato.html` | Formulário de contato              |

## Tecnologias

Visando performance este projeto utiliza as tecnologias abaixo:

- [**uv**](https://github.com/astral-sh/uv) - Para instalação dos pacotes. O arquivo `pyproject.toml` conterá as informações das dependências instaladas.
- [**ruff**](https://github.com/astral-sh/ruff) - Para lint da instalação.
- **Django** — Backend e templates.
- **Tailwind CSS** - Estilização (cerca de 15KB de "custo").
- **Google Fonts** — Tipografia de estilos.

## Processo de desenvolvimento

O desenvolvimento do projeto foi conduzido priorizando estrutura funcional e desempenho, depois ajustes visuais e de usabilidade. As rotas sao carregadas pelo modulo `url` da aplicação, as views retornam os templates HTML e os recursos visuais são servidos através do diretório próprio destinado aos arquivos estáticos. A interface foi estilizada com `Tailwind CSS` e tipografia via `Google Fonts`.

1. Levantamento de requisitos da atividade SA2 conforme documento anexo e definição das paginas a serem utilizadas.
2. Configuração inicial do projeto Django, rotas e estrutura do template.
3. Implementação do template base reutilizável (navbar e footer) na padronização do layout.
4. Criação da pagina inicial com seções de apresentação, atrações, video e galeria.
5. Integração dos arquivos de imagens e ajustes de responsividade com utilitários do próprio `Tailwind CSS`.
6. Inclusão de comportamento interativo na galeria com ampliação das imagens.
7. Validação do funcionamento em servidor local e revisão de estrutura do código com a ferramenta `Ruff`.

### Funcionalidades implementadas

- Navegação entre paginas de Inicio, Sobre e Contato.
- Seção `Header` com identidade visual do projeto.
- Seção de `atracoes` com dados exibidos dinamicamente no template.
- Seção de video incorporado via iframe.
- Galeria de imagens reais carregadas dos arquivos estáticos.
- Recurso de ampliação de imagem na galeria ao clicar (fechamento por botão, clique externo e tecla ESC).
- Layout responsivo para diferentes larguras de tela.
