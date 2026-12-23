import numpy as np
from skimage import io, color
from skimage.feature import graycomatrix, graycoprops

#caminho imagem 
caminho = "data/FLUO-SC/MELANOMA/FLUO_MEL_10.jpg"

#ler imagem
img = io.imread(caminho)

#verificacao if else para converter paracinza 
if len(img.shape) == 3:
    img_gray = color.rgb2gray(img)
else:
    img_gray = img

#converter para os dados, e depois reducao 
img_uint = (img_gray * 255).astype(np.uint8)

#converter para dados necessarios  ( e reduzida )
img_reduzida = (img_uint // 64).astype(np.uint8)

#funcao GLMC e parametros
g = graycomatrix(img_reduzida, [1, 2]  , [0, np.pi/4, np.pi/2], levels=4, # levels sao tons de cinzas quanto mais levels de tons, mais alto a sensibilidade de variacao 
                 normed=True, symmetric=True) # symmetric >> ele ve os pares de pixels vizinhos, if True (1,2) contabiliza, (2,1 ) nn contabiliza, if False, contabiliza tudo, resumindo, true ele tem direcoes rigidas, norte sul, if false ignora 


#sobre os parametros [1,2]
# aq [1], o GLCM fazia 1 unica matriz onde ele compara com o vizinho para achar a diferenca de tom, ja se for [1,2] vc cria 2 matrizes, uma onde compara com seu vizinho direto, e outra vizinhos pulanndo 1 espaco, ou seja, vizinhos diretos e vizinhso " de tabela "  
 
#extrair propriedades
contrast = graycoprops(g, 'contrast')


print("Contraste calculado: ( imagem reduzida 4 levels ) \n ", contrast)
