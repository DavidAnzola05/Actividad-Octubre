import pandas as pd
import os

datos_DAAC = {
    'Nombre_DAAC': ['Alice DAAC', 'Bob DAAC', 'Charlie DAAC'],
    'Edad_DAAC': [25, 30, 35],
    'Ciudad_DAAC': ['Nueva York', 'Londres', 'París']
}

df_DAAC = pd.DataFrame(datos_DAAC)
print("DataFrame DAAC original:\n", df_DAAC)

csv_file_DAAC = 'datos_DAAC.csv'
df_DAAC.to_csv(csv_file_DAAC, index=False)
print(f"\nDataFrame DAAC guardado en '{csv_file_DAAC}'.")

if os.path.exists(csv_file_DAAC):
    df_csv_DAAC = pd.read_csv(csv_file_DAAC)
    print(f"\nDataFrame DAAC leído desde '{csv_file_DAAC}':\n", df_csv_DAAC)

excel_file_DAAC = 'datos_DAAC.xlsx'
df_DAAC.to_excel(excel_file_DAAC, index=False, sheet_name='Personas_DAAC')
print(f"\nDataFrame DAAC guardado en '{excel_file_DAAC}' en la hoja 'Personas_DAAC'.")

if os.path.exists(excel_file_DAAC):
    df_excel_DAAC = pd.read_excel(excel_file_DAAC, sheet_name='Personas_DAAC')
    print(f"\nDataFrame DAAC leído desde '{excel_file_DAAC}':\n", df_excel_DAAC)

print("\nColumnas del DataFrame DAAC:", df_csv_DAAC.columns)
print("Edad promedio DAAC:", df_csv_DAAC['Edad_DAAC'].mean())
print("Personas DAAC mayores de 28:\n", df_csv_DAAC[df_csv_DAAC['Edad_DAAC'] > 28])

df_csv_DAAC['Pais_DAAC'] = ['USA', 'UK', 'Francia']
df_csv_DAAC.to_csv('datos_modificados_DAAC.csv', index=False)
print("\nDataFrame DAAC modificado y guardado en 'datos_modificados_DAAC.csv':\n", df_csv_DAAC)
