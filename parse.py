import pandas as pd
import matplotlib.pyplot as plt

# Ler o ficheiro CSV
dados = pd.read_csv("dados.csv")

# Calcular estatísticas
media = dados.mean()
mediana = dados.median()
desvio = dados.std()

print("Média:")
print(media)
print("\nMediana:")
print(mediana)
print("\nDesvio padrão:")
print(desvio)

# Fazer um gráfico de dispersão
plt.scatter(dados['coluna1'], dados['coluna2'])
plt.xlabel('coluna1')
plt.ylabel('coluna2')
plt.title('Gráfico de dispersão: coluna1 vs coluna2')
plt.show()
