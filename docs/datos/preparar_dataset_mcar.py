"""Preparación compartida de Online Shoppers: MCAR al 10 %, semilla 42.

Conserva el original. Si los dos resultados ya existen, verifica su contenido sin
sobrescribirlos. Las posiciones del respaldo se cuentan desde cero.
"""
from pathlib import Path
import hashlib
import numpy as np
import pandas as pd

RAIZ = Path(__file__).resolve().parents[2]
ORIGINAL = RAIZ / 'data/raw/online_shoppers_intention.csv'
ANALITICA = RAIZ / 'data/processed/online_shoppers_intention_mcar.csv'
RESPALDO = RAIZ / 'docs/evidencias/datos/valores-originales-mcar.csv'
VARIABLES = ['ProductRelated_Duration', 'BounceRates']
SHA_ORIGINAL = 'b3055ee355f59134d851d32641183cb4a8b45def7124d2f50442a042f358e0d9'


def main():
    if hashlib.sha256(ORIGINAL.read_bytes()).hexdigest() != SHA_ORIGINAL:
        raise ValueError('La huella del CSV original no coincide con la fuente documentada.')
    original = pd.read_csv(ORIGINAL)
    if original.shape != (12330,18) or original.isna().any().any():
        raise ValueError('La estructura o los datos perdidos originales no corresponden a la fuente.')

    # Esta misma secuencia de selección se utilizó en la preparación de PowerShell.
    esperada = original.copy()
    rng = np.random.default_rng(42)
    cantidad = round(len(original)*0.10)
    respaldos = []
    for variable in VARIABLES:
        filas = np.sort(rng.choice(original.index,size=cantidad,replace=False))
        respaldos.append(pd.DataFrame({'fila_csv_base_0':filas,'variable':variable,
            'valor_original':original.loc[filas,variable].to_numpy()}))
        esperada.loc[filas,variable] = np.nan
    esperado_respaldo = pd.concat(respaldos,ignore_index=True)

    if ANALITICA.exists() and RESPALDO.exists():
        analitica = pd.read_csv(ANALITICA)
        respaldo = pd.read_csv(RESPALDO)
        pd.testing.assert_frame_equal(analitica,esperada,check_dtype=False,
                                      check_exact=False,rtol=1e-12,atol=1e-12)
        pd.testing.assert_frame_equal(respaldo,esperado_respaldo,check_dtype=False,
                                      check_exact=False,rtol=1e-12,atol=1e-12)
        print('Preparación MCAR existente verificada; se conservaron ambos archivos.')
    elif ANALITICA.exists() or RESPALDO.exists():
        raise FileExistsError('Solo existe uno de los dos archivos preparados. Revisa la copia y su respaldo antes de continuar.')
    else:
        ANALITICA.parent.mkdir(parents=True,exist_ok=True)
        RESPALDO.parent.mkdir(parents=True,exist_ok=True)
        esperada.to_csv(ANALITICA,index=False)
        esperado_respaldo.to_csv(RESPALDO,index=False)
        print('Preparación MCAR creada: 1.233 datos perdidos por variable; semilla 42.')
    print('Copia analítica:',ANALITICA.relative_to(RAIZ))
    print('Respaldo:',RESPALDO.relative_to(RAIZ))


if __name__ == '__main__':
    main()
