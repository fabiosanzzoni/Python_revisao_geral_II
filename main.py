import os

pasta_atual = os.getcwd()

arquivos_da_pasta = os.listdir()

print(f'Estou na pasta {pasta_atual} e ela tem os seguintes arquivos e pastas:')

for item in arquivos_da_pasta:
    print(item)