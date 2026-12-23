# Anàlisi de les explotacions agràries de Catalunya (DUN, 2019–2026)

Anàlisi exploratòria i estadística del *Mapa d'explotacions agrícoles (DUN) de Catalunya*: mida i estructura de les explotacions, titulars i relleu generacional, ajuts, venda de proximitat, explotacions prioritàries (EAP), perfils territorials i qualitat de les dades.

Projecte d'aprenentatge fet amb Python (pandas, SQL, statsmodels, scikit-learn, geopandas).

![Perfils de comarques](figures/perfils_comarques.png)

## Resultats principals (campanya 2026, 40.856 explotacions)

- **Mida:** la mediana és de 9,4 ha i la mitjana de 33,7 ha; només el 7,8 % supera les 100 ha i prop del 52 % en té menys de 10.
- **Venda de proximitat:** 5,9 % de les explotacions (2.401). Es concentra al Maresme (≈ 46 %) i al Baix Llobregat (≈ 45 %), i es manté alta també fora de l'horticultura.
- **EAP:** 21,5 % (8.773). Pirineu i Prepirineu 39–54 %; sud de Tarragona 5–12 %.
- **Regressió logística** (venda de proximitat, controlant per OTE, comarca i mida): les EAP tenen unes 2,8 vegades més *odds* de vendre en proximitat. Per edat, el grup 35–44 anys (OR 1,83) i el de 45–54 (1,54) superen els menors de 35; els de 65 o més, menys (0,49). El sexe no és significatiu (p = 0,056).
- **Perfils territorials (KMeans, k = 5):** periurbà hortícola, muntanya ramadera, permanents amb parcel·la petita, intermèdia amb venda directa, i interior extensiu i mixt.
- **Qualitat de dades:** `HA_DEC` està limitada a 999,94 ha a totes les campanyes (filtre de l'origen), així que mitjana i Gini queden lleugerament subestimats. Més detalls al quadern 01.

![Mapes resum](figures/mapas_resumen.png)

## Estructura

| Quadern | Contingut |
|---|---|
| `notebooks/01_carga_y_calidad.ipynb` | Càrrega, neteja, DOP i taula de qualitat de dades |
| `notebooks/02_estructura.ipynb` | Mida, OTE, tipus de titular, edat i relleu generacional |
| `notebooks/03_evolucion_ayudas_opfh.ipynb` | Evolució 2019–2026 (SQL), ajuts PAC, OPFH |
| `notebooks/04_venda_eap_regresion.ipynb` | Venda de proximitat, EAP, regressió logística |
| `notebooks/05_territoris_mapes_concentracio.ipynb` | KMeans, mapes, corba de Lorenz i Gini |
| `dun.py` | Càrrega i neteja comunes (tots els quaderns la fan servir) |

## Com reproduir-ho

```bash
pip install -r requirements.txt
jupyter lab
```

Els quaderns s'executen en ordre numèric o independentment: cadascun carrega les dades amb `dun.cargar()`.

## Dades (no incloses al repositori)

Posa aquests fitxers a la carpeta `data/`:

1. **DUN de Catalunya**: *Mapa d'explotacions agrícoles (DUN) de Catalunya*, Dades Obertes de la Generalitat de Catalunya (CSV, es cerca per nom `Mapa_d*DUN*.csv`).
2. **`DESCRIPCIO_AJUTS_DOP.xlsx`**: taula de descripcions de DOP i ajuts (fulls `DOP` i `AJUTS`).
3. **`divisions-administratives-v2r2-20260120.gpkg`** (només quadern 05): Divisions administratives de l'ICGC, capa `_54_comarques-250000`, llicència CC BY 4.0.

## Notes

- Les sortides dels quaderns es conserven perquè GitHub mostri els gràfics. Per refrescar-les: *Restart & Run All*.
- `DATA_NAIX` és un any, no una data; a les persones jurídiques l'1970 és un valor de farciment.
- El fitxer no conté geometria de parcel·les, així que no es pot calcular la fragmentació.

## Fonts i llicències

- Generalitat de Catalunya: Mapa d'explotacions agrícoles (DUN), dades obertes.
- Institut Cartogràfic i Geològic de Catalunya (ICGC): Divisions administratives v2r2, llicència CC BY 4.0.