import pandas as pd 
import os 

os.system('cls')
df_planilha_moveis = pd.read_csv('./Aula03/planilha_moveis.csv')
#print(df_planilha_moveis)

df_planilha_moveis['Custo Total'] = (
    (df_planilha_moveis['Vendidos'] * df_planilha_moveis['Preco'])
)
print(df_planilha_moveis)

total_custos = df_planilha_moveis['Custo Total (R$)'].sum()
media_custos = df_planilha_moveis['Custo Total (R$)'].mean()
menor_custo = df_planilha_moveis['Custo Total (R$)'].min()
maior_custo = df_planilha_moveis['Custo Total (R$)'].max()

print(40*"=")
print('\nResumo: (R$)')
print(f'Total:{total_custos}')
print(f'Média de Custo:{media_custos}')
print(f'Menor Custo:{menor_custo}')
print(f'Maior Custo:{maior_custo}')

