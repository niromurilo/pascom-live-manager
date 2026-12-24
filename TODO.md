# O que falta

Lista do que ainda não existe. O que já foi feito está no [histórico](docs/CHANGELOG.md).

## Animated Lower Thirds

- [ ] Descobrir sozinho a pasta do Animated Lower Thirds, ou deixar escolher.
- [ ] Copiar o JSON para essa pasta, para o operador não precisar procurar.
- [ ] Avisar quando o Animated Lower Thirds não estiver configurado no OBS.

O clique em Import continua manual, por decisão: veja a decisão 10 em [docs/Decisoes.md](docs/Decisoes.md).

## Liturgia e textos

- [ ] Testar mais formatos de citação bíblica e dias litúrgicos diferentes.
- [ ] Dar uma mensagem mais clara quando o site da liturgia mudar.
- [ ] Permitir modelos próprios de título e descrição para cada paróquia.

## Janela

- [ ] Mostrar os dados para conferência antes de gerar os arquivos.
- [ ] Guardar as configurações de mais de uma paróquia.

## Testes manuais

- [ ] Pastas com espaço, acento e dentro do OneDrive.
- [ ] Instalação em outro computador.
- [ ] Troca dos textos durante uma transmissão real no OBS.

## Limpeza do código

- [ ] Tirar `obsws-python` do `requirements.txt` e as variáveis `OBS_*` do `config.py` e do `.env.example`: nada mais usa.
- [ ] Colocar no instalador (`PascomLiveManager.iss`) o mesmo número de versão da release.

## Ideias para depois

- [ ] Histórico das transmissões.
- [ ] Integração com o YouTube.
