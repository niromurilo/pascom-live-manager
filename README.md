# Pascom Live Manager

[![Tests](https://github.com/niromurilo/pascom-live-manager/actions/workflows/tests.yml/badge.svg)](https://github.com/niromurilo/pascom-live-manager/actions/workflows/tests.yml)

Programa em Python que prepara os arquivos de uma transmissão de missa. Ele busca a liturgia do dia e gera o título, a descrição e os textos que aparecem na tela (Lower Thirds) no OBS Studio.

Foi feito para a Pascom (Pastoral da Comunicação), para não repetir essa preparação à mão a cada missa.

## O que ele faz

- Busca a liturgia do dia no site da Canção Nova.
- Gera o título, a descrição do vídeo e um resumo para conferência.
- Gera o JSON com leituras, salmo, evangelho, preces, celebrante e PIX para o Animated Lower Thirds.
- Copia os logos escolhidos para a pasta de saída.
- Guarda logos, preces e chave PIX da paróquia para a próxima vez, só no computador de quem usa.

Dá para usar pela janela (Windows) ou pelo terminal.

## Limites

- **O Import é manual.** O programa gera o JSON, mas o operador clica em Import no painel do Animated Lower Thirds. O motivo está em [docs/Decisoes.md](docs/Decisoes.md), decisão 10.
- **Depende do site da Canção Nova.** Se a página mudar, a busca precisa ser ajustada.
- **Precisa de internet** para buscar a liturgia.
- **A janela é só para Windows.** O OBS e o Animated Lower Thirds não vêm junto.

## Instalar

### Usando o instalador (Windows)

1. Baixe o `.zip` na página de [Releases](https://github.com/niromurilo/pascom-live-manager/releases).
2. Extraia o `.zip` e execute o instalador.

A versão publicada é a 1.1.0. O que mudou depois dela está no [histórico](docs/CHANGELOG.md).

### Pelo código

Precisa do Python 3.12 ou mais novo.

```bash
git clone https://github.com/niromurilo/pascom-live-manager.git
cd pascom-live-manager
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

## Usar

Pela janela:

```bash
python main.py
```

1. Na primeira vez, escolha os logos e preencha preces e chave PIX. Fica salvo.
2. Informe a paróquia, o celebrante (opcional) e a pasta de saída.
3. Clique em **Preparar transmissão**.
4. No OBS, abra o painel do Animated Lower Thirds e importe o JSON gerado.

Pelo terminal:

```bash
python preparar_transmissao.py --paroquia "Nome da paróquia" --celebrante "Nome do celebrante"
```

Arquivos gerados:

| Arquivo | Conteúdo |
|---|---|
| `titulo.txt` | Título da transmissão |
| `descricao.txt` | Descrição do vídeo, com as citações das leituras |
| `resumo.txt` | Tudo o que foi preparado, para conferir |
| `animated_lower_thirds_liturgia.json` | Textos e logos para importar no Animated Lower Thirds |

Como preparar o OBS: [docs/CONFIG.md](docs/CONFIG.md). Passo a passo do dia: [docs/GUIA_OPERACIONAL.md](docs/GUIA_OPERACIONAL.md).

## Testes

```bash
pip install pytest
pytest tests/
```

Os testes não usam internet nem o OBS. O GitHub Actions roda os mesmos testes a cada pull request.

## Organização do código

| Caminho | O que faz |
|---|---|
| `main.py`, `interface_grafica.py` | Janela em Tkinter |
| `preparar_transmissao.py` | Mesmo processo, pelo terminal |
| `services/preparacao.py` | Junta as etapas; a janela e o terminal usam este arquivo |
| `buscar_liturgia.py` | Busca e lê a página da liturgia (Requests e BeautifulSoup) |
| `gerador_descricao.py` | Título e descrição |
| `animated_lower_thirds.py` | Monta e confere o JSON |
| `paroquia_config.py` | Salva as configurações da paróquia |
| `main.spec`, `PascomLiveManager.iss` | Executável (PyInstaller) e instalador (Inno Setup) |
| `tests/` | Testes automáticos |
| `docs/` | [Documentação](docs/Documentação.md) e registro de decisões |

## O que falta

Veja [TODO.md](TODO.md).

## Contribuir

Crie uma branch a partir da `main`, use [Conventional Commits](https://www.conventionalcommits.org/pt-br/) e abra um pull request.

## Licença

[MIT](LICENSE)
