import matplotlib.pyplot as plt
import os
from skimage import io, filters
from skimage.filters import try_all_threshold

# 1. CONFIGURAÇÕES INICIAIS
caminho_pasta = "data/FLUO-SC/MELANOMA"

# PARÂMETRO MANUAL: Ajuste o desfoque aqui (0 para original, 1.0 a 3.0 para suavizar)
MEU_SIGMA = 1.0 

# 2. LISTAR AS IMAGENS
arquivos = [f for f in os.listdir(caminho_pasta) if f.lower().endswith(('.png', '.jpg', '.jpeg'))]

print(f"Iniciando comparativo para {len(arquivos)} imagens...")

# 3. LOOP DE PROCESSAMENTO
for nome_arquivo in arquivos:
    caminho_completo = os.path.join(caminho_pasta, nome_arquivo)
    
    try:
        # Carrega a imagem
        image = io.imread(caminho_completo, as_gray=True)
        
        # Aplica o parâmetro de suavização (muda o resultado de todos os filtros)
        if MEU_SIGMA > 0:
            image = filters.gaussian(image, sigma=MEU_SIGMA)

        # Roda o comparativo geral (Otsu, Li, Yen, Isodata, Mean, Minimum, Triangle)
        # Este comando gera automaticamente a grade de comparação
        fig, ax = try_all_threshold(image, figsize=(10, 8), verbose=False)
        
        # Título com o nome do arquivo e o parâmetro usado
        plt.suptitle(f"Arquivo: {nome_arquivo} | Sigma: {MEU_SIGMA}", fontsize=14)
        
        print(f"Exibindo comparativo de: {nome_arquivo}")
        plt.show()
        
        # O código pausa aqui até você fechar a janela da imagem atual

    except Exception as e:
        print(f"Não foi possível processar {nome_arquivo}: {e}")

print("Todos os arquivos foram processados.")