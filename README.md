# Costa em Movimento: João Pessoa, Cabedelo e Região

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25495637.svg)](https://doi.org/10.5281/zenodo.25495637)

Mapa interativo da costa da Paraíba, da Ponta do Seixas e João Pessoa até Cabedelo e Lucena, com estimativas de maré, correntes e vento atualizadas a cada 3 horas. LAB.TAO / ICTI-UFBA.

**Mapa:** https://labtao-ufba.github.io/costa-em-movimento-pb/

## O que mostra

- Maré prevista em frente à barra de Cabedelo, com preamares e baixa-mares dos próximos dias.
- Correntes no mar aberto (Copernicus/Météo-France SMOC) e vento a 10 m (modelos globais), via Open-Meteo.
- Corrente de maré no estuário do rio Paraíba: modelo esquemático de enchimento do LAB.TAO, comandado pela maré prevista (sem vazão fluvial).
- Melhores horários de maré baixa durante o dia para as piscinas naturais (Picãozinho, Seixas, Areia Vermelha).

## Atualização

O GitHub Actions roda `scripts/atualizar.py` a cada 3 horas e grava `data/atual.json`. `python scripts/atualizar.py --exemplo` gera dados sintéticos sem internet.

## Arquivos

| Arquivo | O que é |
|---|---|
| `index.html` | A página (mapa, partículas, painéis, linha do tempo). |
| `base.webp` | Fundo do mapa (linha de costa GSHHG e limites IBGE). |
| `field.json` | Campo de corrente de maré dos estuários, máscara de água e de estuário. |
| `data/atual.json` | Dados de 1 dia antes até 3 dias à frente, de hora em hora. Nas coletas até 27/12/2026 15h18 UTC, o nível do mar e as correntes estão rotulados 30 min antes da hora certa; a Open-Meteo corrigiu a fonte em seguida. |
| `scripts/atualizar.py` | Coleta na Open-Meteo, sem dependências externas. |
| `.github/workflows/atualizar.yml` | Agenda a atualização. |

## Fontes e limites

- Maré e correntes: Copernicus Marine / Météo-France SMOC (≈8 km), via Open-Meteo Marine API. doi:10.48670/moi-00017 e doi:10.48670/moi-00016.
- Vento a 10 m: modelos ECMWF, NOAA NCEP e DWD, via Open-Meteo (uso não comercial, CC BY 4.0).
- Linha de costa: GSHHG, resolução completa (Wessel & Smith, NOAA/NCEI, LGPL). Limites municipais: IBGE (via geodata-br).
- Os modelos não resolvem os recifes costeiros nem a escala de praia. Não é dado para navegação; horários oficiais de maré: Tábuas de Marés da Marinha (DHN/CHM), Porto de Cabedelo.
- Página produzida com apoio do Claude (Anthropic), sob supervisão do LAB.TAO.

## Como citar

Veja `CITATION.cff` (botão *Cite this repository* no GitHub). Cada versão publicada recebe um DOI no Zenodo.

## Licença

- **Código** (`index.html`, `scripts/`, `.github/`): Apache License 2.0 — ver `LICENSE`.
- **Logotipos** do LAB.TAO e da UFBA (`img/`): marcas das respectivas instituições, **não** cobertas pela licença do código.
- **Dados** em `data/` e o fundo do mapa seguem os termos das fontes citadas acima.
