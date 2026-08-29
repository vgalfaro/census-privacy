import cudf as pd
def unique_vectors(df: pd.DataFrame, quasi_identifiers: list) -> int: 
    # Retorna el número de combinaciones únicas de los identificadores
    return len(df[quasi_identifiers].drop_duplicates())

def count_unique_vectors(df: pd.DataFrame, quasi_identifiers: list, f: int): 
    # Retorna el número de combinaciones que se repiten exactamente f veces
    counts = df[quasi_identifiers].value_counts(dropna=False)
    counts_by_vector = counts.reset_index(name='count')

    return int((counts_by_vector['count'] == f).sum())

def calculate_global_risk(df: pd.DataFrame, quasi_identifiers: list) -> float:
    # Calcula el riesgo global respecto a un grupo de qis
    n = unique_vectors(df, quasi_identifiers)
    N = len(df)
    return n / N if N > 0 else 0

def calculate_base_risk(df: pd.DataFrame, quasi_identifiers: list) -> float:
    # Calcula el riesgo base respecto a un grupo de qis
    if len(quasi_identifiers) == 0:
        return 0

    n1 = count_unique_vectors(df, quasi_identifiers, 1)
    N = len(df)
    return n1 / N if N > 0 else 0

def leaveoneout(df: pd.DataFrame, quasi_identifiers: list, n_unique_vectors_1: int) -> list:
    resultados = []
    # algoritmo leave-one-out 
    for feature in quasi_identifiers:
        # Creamos el vector excluyendo la variable actual
        subset_quasi_identifiers = [q for q in quasi_identifiers if q != feature]
        
        # Calculamos cuántas personas únicas quedan SIN esta variable
        unique_wo_feature = count_unique_vectors(df, subset_quasi_identifiers, 1)
        
        # El "Poder Identificador"
        absolute_impact = n_unique_vectors_1 - unique_wo_feature
        
        resultados.append({
            'Variable Eliminada': feature,
            'Unicos Restantes': unique_wo_feature,
            'Poder Identificador (Personas)': absolute_impact,
            'Poder Identificador (%)': round(absolute_impact / n_unique_vectors_1 * 100, 3) if n_unique_vectors_1 > 0 else 0
        })
    return resultados