# Costa em Movimento: João Pessoa, Cabedelo e Região

Painel de estimativas de maré, correntes e vento da costa da Paraíba, da Ponta do Seixas a Lucena, com o estuário do rio Paraíba (Cabedelo, Bayeux, ilha da Restinga) e os recifes de Picãozinho e Areia Vermelha.
Site: https://labtao-ufba.github.io/costa-em-movimento-pb/ · DOI de todas as versões: 10.5281/zenodo.25495637.

## Arquivos

- `index.html`: página inteira. Recorte do mapa: `W=-34.97, S=-7.18, E=-34.74, N=-6.86`, imagem de 1400×1962 px. Cartões: maré na barra de Cabedelo, vento em João Pessoa, corrente costeira e ondas em frente a Cabedelo, e "Piscinas naturais: maré baixa durante o dia" (próximas baixa-mares entre 06h e 17h).
- `base.webp`, `field.json`: mapa base e campo do estuário (inclui a máscara `es` do estuário). Linha de costa GSHHG resolução máxima (Wessel & Smith, NOAA/NCEI, LGPL), porque a base OSM simplificada apagava o estuário. Gerados fora do repositório; mudar o recorte exige regerar os dois.
- `scripts/atualizar.py`: ponto de maré (-6.97, -34.80), 9 pontos de corrente e 5 de vento, todos dentro do recorte.
- `data/atual.json` e `data/arquivo/`: como na BTS. Workflow cron "17 */3 * * *".

## Cuidados específicos

- Corrente costeira corre para o norte-noroeste (Corrente Norte do Brasil).
- Vazão do rio Paraíba não está no modelo do estuário.
- Os horários das piscinas são previsão de modelo: o texto manda confirmar com os operadores locais e a tábua da Marinha para o Porto de Cabedelo. Mantenha esse aviso.
- O recorte anterior (até a Baía da Traição, com Mamanguape e Miriri) foi abandonado antes da v1.0.0 para ganhar detalhe.

## Mudança na fonte em 27/12/2026 (SMOC)

Até a coleta de 27/12/2026 15h18 (UTC), a Open-Meteo entregava o nível do mar e as correntes rotulados 30 min antes da hora certa. Ela corrigiu isso (PR 2516 da Open-Meteo), e a coleta de 27/12/2026 18h18 já vem certa. A página **não** soma mais 30 min. `data/arquivo/` guarda os valores como chegaram: some 30 min só às coletas até 27/12/2026 15h18. Na mesma data as coordenadas das células do modelo mudaram em 1/24° (cerca de 4,6 km), então o mesmo pedido pode cair em outra célula.

## Regras comuns (programa Costa em Movimento, LAB.TAO / ICTI-UFBA)

- Responda e escreva em português do Brasil. Coordenador: Prof. André Luis Sousa Sena (ORCID 0000-0001-8370-9987).
- O que se mostra é **previsão de modelo numérico, não medição**. Nunca chame de "ao vivo" ou "tempo real". O aviso "Previsão de modelos numéricos, não medição em tempo real. Não use para navegação." fica sempre visível na página.
- Acessibilidade: o coordenador é daltônico. Toda informação visual precisa estar codificada por forma, padrão, posição, textura ou rótulo, nunca só pela cor. Hoje: correntes em traço contínuo, vento em trilha pontilhada; setas, ▲/▼/◆ e rótulos de texto.
- Um robô (labtao-bot) faz commit em `data/` a cada 3 h. Antes de dar push, rode `git pull --rebase`. Não edite à mão nada dentro de `data/` e não apague arquivos de `data/arquivo/`: é a série histórica usada nos artigos de validação.
- O workflow precisa manter `permissions: contents: write`, porque a organização bloqueia a escrita padrão.
- Fontes via Open-Meteo (uso não comercial; dados CC BY 4.0): nível do mar e correntes Météo-France SMOC / Copernicus Marine (~0,08°), ondas MFWAM, vento e pressão ECMWF/NOAA/DWD. Mantenha os créditos das fontes e "Página produzida com apoio do Claude (Anthropic), sob supervisão do LAB.TAO".
- Código sob Apache-2.0. Os logos do LAB.TAO e da UFBA (`img/`) ficam fora da licença e não devem ser alterados nem recoloridos. O símbolo atual do LAB.TAO é o olho/íris sobre ondas.
- Mudança visível ao público (texto, título, recorte do mapa, nova versão, release) precisa de confirmação do coordenador antes do push. Release no GitHub gera nova versão no Zenodo automaticamente.
- Sem dependências pesadas: a página é HTML/JS estático em GitHub Pages (branch `main`, raiz); scripts em Python só com a biblioteca padrão.
