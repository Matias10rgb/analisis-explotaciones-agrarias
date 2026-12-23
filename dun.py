"""Càrrega i neteja compartida de les dades DUN (explotacions agrícoles de Catalunya).

Tots els quaderns fan servir aquest mòdul perquè la neteja sigui idèntica a tots.

Fitxers esperats a la carpeta ``data/`` (vegeu README.md):
  - Mapa_d’explotacions_agrícoles_(DUN)_de_Catalunya_*.csv
  - DESCRIPCIO_AJUTS_DOP.xlsx
  - divisions-administratives-v2r2-20260120.gpkg   (només al quadern 05)
"""
from pathlib import Path

import numpy as np
import pandas as pd

ARREL = Path(__file__).resolve().parent
DATA_DIR = ARREL / "data"
FIG_DIR = ARREL / "figures"

XLSX = DATA_DIR / "DESCRIPCIO_AJUTS_DOP.xlsx"
GPKG = DATA_DIR / "divisions-administratives-v2r2-20260120.gpkg"
CAPA_COMARQUES = "_54_comarques-250000"
CAMPANYA_ACTUAL = 2026


def _trobar_csv():
    """Retorna el CSV del DUN a data/ (el nom porta apòstrof i accents i la data canvia)."""
    candidats = sorted(DATA_DIR.glob("Mapa_d*DUN*.csv"))
    if not candidats:
        raise FileNotFoundError(
            f"No trobo el CSV del DUN a {DATA_DIR}. Baixa'l de Dades Obertes "
            "(vegeu README.md) i posa'l en aquesta carpeta."
        )
    return candidats[-1]


def csv_path():
    return _trobar_csv()


def cargar(verbose=False):
    """Llegeix i neteja el CSV.

    Passos (en aquest ordre):
      1. HA_DEC a número (la coma decimal es converteix en punt).
      2. DATA_NAIX a número; anys fora de 1900-2008 -> NaN.
      3. OC, CODI_PRO, C_MUN_INE com a text.
      4. S'eliminen files totalment duplicades.
      5. df_2026 = campanya 2026 (encara amb les files sense hectàrees).
      6. Es treuen de df_explotacions les files amb HA_DEC <= 0 o nul·la.

    Retorna (df_explotacions, df_2026).
    """
    df = pd.read_csv(_trobar_csv(), low_memory=False)
    if verbose:
        print("Files inicials:", len(df))

    df["HA_DEC"] = pd.to_numeric(
        df["HA_DEC"].astype(str).str.replace(",", ".", regex=False), errors="coerce"
    )

    df["DATA_NAIX"] = pd.to_numeric(df["DATA_NAIX"], errors="coerce")
    fora_rang = (df["DATA_NAIX"] < 1900) | (df["DATA_NAIX"] > 2008)
    if verbose:
        print("Dates de naixement fora de rang:", fora_rang.sum())
    df.loc[fora_rang, "DATA_NAIX"] = np.nan

    for col in ["OC", "CODI_PRO", "C_MUN_INE"]:
        df[col] = df[col].astype("string")

    if verbose:
        print("Duplicats:", df.duplicated().sum())
    df = df.drop_duplicates()

    df_2026 = df[df["CAMPANYA"] == CAMPANYA_ACTUAL].copy()

    if verbose:
        print("HA_DEC nuls:", df["HA_DEC"].isna().sum(),
              "| HA_DEC <= 0:", (df["HA_DEC"] <= 0).sum())
    df = df[df["HA_DEC"] > 0].copy()
    if verbose:
        print("Files finals:", len(df), "| files campanya 2026:", len(df_2026))
    return df, df_2026


def por_explotacio(df_2026):
    """Una fila per explotació (ID_EXP) amb les columnes que fan servir els quaderns.

    HA = suma d'hectàrees; VENDA_PROX i EAP = 'max' (0/1, són constants per explotació);
    ES_HORT = l'OTE comença per 211 (hortícoles).
    """
    e = df_2026.groupby("ID_EXP").agg(
        OTE=("OTE", "first"),
        NATURALESA=("NATURALESA", "first"),
        NOM_OC=("NOM_OC", "first"),
        DATA_NAIX=("DATA_NAIX", "first"),
        HA=("HA_DEC", "sum"),
        VENDA_PROX=("VENDA_PROX", "max"),
        EAP=("EAP", "max"),
    ).reset_index()
    e["ES_HORT"] = e["OTE"].str.startswith("211").fillna(False).astype(bool)
    return e
