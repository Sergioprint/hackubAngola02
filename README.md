# HackHubAngola #

«Plataforma tecnológica para descoberta e divulgação de oportunidades na área das TIC em Angola e África.»

## Sobre o projeto

O HackHubAngola é uma plataforma digital criada para aproximar jovens, estudantes, programadores e profissionais de tecnologia das principais oportunidades do ecossistema tecnológico.

A plataforma reúne e organiza oportunidades que podem estar espalhadas por diferentes canais, facilitando o acesso a:

- Hackathons
- Concursos de programação
- Oportunidades de cibersegurança
- Inteligência Artificial
- Estágios
- Conferências e eventos tecnológicos
- Outros programas e oportunidades relacionados às TIC

---

### Objetivo

O principal objetivo do HackHubAngola é tornar as oportunidades tecnológicas mais acessíveis.

Em vez de o utilizador precisar procurar oportunidades em várias páginas, redes sociais e websites, a plataforma pretende centralizar essas informações num único ambiente.

### Missão

«Trazer a tecnologia mais próxima do povo.»

### Visão

Construir uma das principais plataformas de descoberta e divulgação de oportunidades tecnológicas em África.

---

## Principais funcionalidades

#### Feed de oportunidades

O utilizador pode visualizar oportunidades através de um feed inspirado em redes sociais.

Cada publicação pode apresentar:

- Título
- Descrição
- Imagem
- Categoria
- Organização responsável
- Fonte
- Data de publicação
- Link original

---

## Hackathons

Uma das principais prioridades da plataforma é facilitar a descoberta de hackathons.

Os utilizadores podem encontrar informações como:

- Nome do hackathon
- Organização
- Prazo de inscrição
- Localização
- Link de inscrição
- Descrição
- Requisitos

---

## Concursos de programação

A plataforma também centraliza concursos e desafios de programação. Tal como:

- Competições de algoritmos
- Desafios de desenvolvimento
- Competições universitárias
- Desafios de empresas
- Programas de inovação

---

## Inteligência Artificial

A arquitetura do projeto prevê a utilização de IA para auxiliar na análise das oportunidades.

A IA poderá ser utilizada para:

- Classificar automaticamente conteúdos;
- Resumir oportunidades e anúcios;
- Identificar categorias;
- recomendar vagas e projectos,
- sugerir pessoas a seguir
- Analisar projectos, currículos, vagas e hackathons;
- Facilitar pesquisas
- Melhorar a descoberta de oportunidades

Depois recomendará conteúdos personalizados para cada utilizador.

---

## Origem dos conteúdos

As oportunidades podem chegar à plataforma através de diferentes fontes.

* API

Integração com APIs disponibilizadas por serviços externos.

* Scraping

Coleta automatizada de informações públicas de websites e outras fontes permitidas.

* Administração

Administradores podem inserir e gerir oportunidades manualmente.

A ideia é que o HackHubAngola não dependa exclusivamente de publicações criadas manualmente pela equipa.

---

## Organizações

Organizações podem ter presença própria na plataforma.

Uma organização pode apresentar:

- Nome
- Logo
- Website
- Redes sociais
- Informações institucionais
- Oportunidades publicadas

A plataforma também permite associar oportunidades às organizações responsáveis.

---

## Utilizadores

O sistema utiliza autenticação para gerir contas. Permite usuário do tipo:

- *Organições*: que poderá publicar *cursos, eventos, bolsas e concursos* (ex.: universidade).

- *Empresa*: que poderá publicar *vagas, hackathons/desafios e eventos*.

- *Programador*: que poderá publicar *projectos e novas conquistas*, comentar, participar em hackathons.

Os utilizadores podem possuir um perfil com informações como:

- Foto
- Nome
- Bio
- Headline
- Cidade
- Website
- GitHub
- LinkedIn
- Skills
- Interesses
- Nível profissional

Tudo isso será separado por permissóes.

---

### Interações

O HackHubAngola possui funcionalidades de interação semelhantes às redes sociais.

Entre elas:

- Curtir
- Comentar
- Favoritar
- Notificações

Essas funcionalidades permitem que o utilizador interaja com as oportunidades publicadas.

---

## Tecnologias

O projeto está sendo desenvolvido utilizando:

Backend

- Python
- Django
- Django REST Framework

Frontend

- HTML5
- CSS3
- JavaScript

Base de dados

Durante o desenvolvimento:

- SQLite

Para produção, a arquitetura poderá utilizar uma base de dados mais adequada ao ambiente de produção.

Outros

- APIs
- Web Scraping
- Inteligência Artificial
- Git
- GitHub

---

## Instalação

1. Clonar o projeto

git clone URL_DO_REPOSITORIO

2. Entrar na pasta

cd HackHubAngola

3. Criar ambiente virtual

Windows:

python -m venv venv

Linux/macOS:

python3 -m venv venv

4. Ativar o ambiente virtual

Windows:

venv\Scripts\activate

Linux/macOS:

source venv/bin/activate

5. Instalar dependências

pip install -r requirements.txt

6. Executar migrações

python manage.py migrate

7. Criar administrador

python manage.py createsuperuser

8. Executar o servidor

python manage.py runserver

Depois acesse:

http://127.0.0.1:8000/

---

# Base de dados

Durante o desenvolvimento, o projeto utiliza SQLite.

Para criar e atualizar as tabelas:

python manage.py makemigrations
python manage.py migrate

---

# Arquitetura

O projeto segue uma arquitetura baseada no padrão do Django:

1. Frontend 
1. Templates / JavaScript
1. Views / Services
1. Models
1. Database

Para funcionalidades mais complexas, a aplicação pode utilizar uma camada de serviços para evitar concentrar demasiada lógica nas views.

---

## Roadmap

Fase 1 — Fundação

- [x] Configuração do Django
- [x] Estrutura inicial
- [x] Sistema de posts
- [x] Feed
- [x] Users
- [x] Organizações
- [x] Perfis
- [x] Interações básicas


Fase 2 — Rede Social

- [ ] Perfil profissional
- [ ] seguir utilizadores
- [ ] likes
- [ ] comentários
- [ ] notificações
- [ ] chat


Fase 3 — Ecossistema

- [ ] projectos
- [ ] Oportunidades
- [ ] Hackathons
- [ ] Eventos
- [ ] Cursos
- [ ] Bolsas

Fase 4 — Lançamento

- [ ] Responsividade completa
- [ ] testes
- [ ] Pesquisa avançada
- [ ] Filtros por categoria
- [ ] Melhorias no feed
- [ ] Dashboard

Fase 5 — Inteligência e automação

- [ ] Integração com APIs
- [ ] Sistema de scraping
- [ ] Reputação
- [ ] Criação de desafios
- [ ] Resumos utilizando IA
- [ ] Pesquisa Global inteligente

Fase 6 — Plataforma

- [ ] Perfis completos de organizações e profissionais
- [ ] Sistema de publicação 
- [ ] Apresentação de projetos
- [ ] API pública
- [ ] Sistema de recomendações

---

# Contribuição

Contribuições são bem-vindas.

Para contribuir:

git clone URL_DO_REPOSITORIO

Crie uma branch:

git checkout -b minha-feature

Faça as alterações e depois:

git add .
git commit -m "Adiciona nova funcionalidade"
git push origin minha-feature

Depois abra um Pull Request.

---

# Licença

Este projeto encontra-se em desenvolvimento.

A definição da licença será adicionada posteriormente.

---

# Projeto

HackHubAngola

Tecnologia, oportunidades e comunidade num só lugar.

Missão: trazer a tecnologia mais próxima do povo.