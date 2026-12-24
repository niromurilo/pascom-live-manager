# Changelog

## Ainda sem versão

### Added

- Chave PIX opcional: sem chave, o painel do PIX não é gerado
- Resumo montado com os mesmos dados do JSON
- Licença MIT

### Fixed

- Leitura do arquivo de configuração salvo com BOM

## v1.1.0

### Added

- Interface gráfica em Tkinter, com tema escuro
- Escolha da pasta de saída
- Logos, preces e chave PIX da paróquia salvos entre os usos
- Executável (PyInstaller) e instalador para Windows (Inno Setup)
- Testes automáticos no GitHub Actions

### Fixed

- Caminhos dos recursos no executável

### Removed

- Arquivos que nada mais usava (`sprint1_titulo.py`, `verificar_site.py`)

## v0.1

### Added

- Busca automática da liturgia
- JSON Animated Lower Thirds
- Título
- Descrição
- Resumo
- Configuração .env

### Changed

- Refatoração em serviços
- Reutilização de funções

### Fixed

- Remoção de senha do repositório