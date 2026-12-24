# Configuração do ambiente

## Requisitos

- Python 3.12 ou mais novo (só para rodar pelo código)
- OBS Studio
- Animated Lower Thirds (versão usada no desenvolvimento: 1.6)

O programa não se conecta ao OBS. Ele gera um JSON, e o operador importa esse arquivo no painel do Animated Lower Thirds.

## Animated Lower Thirds no OBS

1. Adicione `control-panel.html` como doca personalizada do navegador.
2. Adicione `browser-source.html` como fonte de navegador na cena.
3. Confira se os dois apontam para a mesma pasta do Animated Lower Thirds.

Em algumas versões do OBS pode ser preciso usar o endereço `file:///...` na fonte de navegador, em vez de marcar "Arquivo local".

Não é preciso criar cada Lower Third à mão: os textos, os painéis e os logos vêm no JSON.

O que já foi testado nos arquivos dele: [MODIFICACOES_EXTERNAS.md](animated-lower-thirds/MODIFICACOES_EXTERNAS.md).

## Nome da paróquia (opcional)

Para a paróquia já vir preenchida, crie um arquivo `.env` na raiz com:

```env
NOME_PAROQUIA=Nome da paróquia
```
