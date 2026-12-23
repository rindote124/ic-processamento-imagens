import matplotlib.pyplot as plt
from skimage import io, color
from skimage.feature import graycomatrix, graycoprops
from skimage import data
import numpy as np 

# caminho e ler a imagem
caminho_imagem = "data/FLUO-SC/MELANOMA/FLUO_MEL_9.jpg"
image = io.imread(caminho_imagem)  

# verificacao if else para converter paracinza 
if len(image.shape) == 3:
    img_gray = color.rgb2gray(image)
else:
    img_gray = image

# converter para dados necessarios 
img_uint = (img_gray * 255).astype(np.uint8)

print(f"Dimensões da imagem: {img_uint.shape}")

# tamanho do quadrado
PATCH_SIZE = 25 

# fatiamento dos blocos 
lesion_locations = [(280, 454), (305, 650), (630, 650), (455, 415)]
lesion_patches = []
for loc in lesion_locations:
    patch = img_uint[loc[0] : loc[0] + PATCH_SIZE, loc[1] : loc[1] + PATCH_SIZE]
    if patch.size > 0: # garante q o patch n ta vazio 
        lesion_patches.append(patch)

# mesma coisa que no bloco anterior
health_locations = [(900, 150), (85, 970), (840, 900), (150, 150)]
health_patches = []
for loc in health_locations:
    patch = img_uint[loc[0] : loc[0] + PATCH_SIZE, loc[1] : loc[1] + PATCH_SIZE]
    if patch.size > 0: # garante q o patch n ta vazio 
        health_patches.append(patch)

# propriedades do GLCM
xs = [] 
ys = [] 
for patch in lesion_patches + health_patches:
    glcm = graycomatrix(
        patch, distances=[5], angles=[0], levels=256, symmetric=True, normed=True 
    )
    xs.append(graycoprops(glcm, 'dissimilarity')[0, 0]) 
    ys.append(graycoprops(glcm, 'correlation')[0, 0]) 

fig = plt.figure(figsize=(8, 8))

# imagem original
ax = fig.add_subplot(3, 2, 1)
ax.imshow(img_uint, cmap=plt.cm.gray, vmin=0, vmax=255)

# marcando e numerando a Lesão (apenas se o patch existir)
for i, (y, x) in enumerate(lesion_locations[:len(lesion_patches)]):
    ax.plot(x + PATCH_SIZE / 2, y + PATCH_SIZE / 2, 'gs')
    ax.text(x, y - 5, f"{i + 1}", color='lime', fontsize=10, fontweight='bold')

# marcando e numerando a pele saudavel
for i, (y, x) in enumerate(health_locations[:len(health_patches)]):
    ax.plot(x + PATCH_SIZE / 2, y + PATCH_SIZE / 2, 'bs')
    ax.text(x, y - 5, f"{i + 1}", color='cyan', fontsize=10, fontweight='bold')

ax.set_xlabel('Original Image (Numbered Patches)')
ax.set_xticks([])
ax.set_yticks([])
ax.axis('image')

# plotando as propriedades
ax = fig.add_subplot(3, 2, 2)

ax.plot(xs[: len(lesion_patches)], ys[: len(lesion_patches)], 'go', label='Lesion skin')
for i in range(len(lesion_patches)):
    ax.text(xs[i], ys[i], f"{i + 1}", color='green', fontsize=9, va='bottom', ha='right')

ax.plot(xs[len(lesion_patches) :], ys[len(lesion_patches) :], 'bo', label='Health skin')
for i in range(len(health_patches)):
    idx = i + len(lesion_patches)
    ax.text(xs[idx], ys[idx], f"{i + 1}", color='blue', fontsize=9, va='bottom', ha='right')

ax.set_xlabel('GLCM Dissimilarity') 
ax.set_ylabel('GLCM Correlation')
ax.legend()

# exibe os recortes
for i, patch in enumerate(lesion_patches):
    ax = fig.add_subplot(3, len(lesion_patches), len(lesion_patches) * 1 + i + 1)
    ax.imshow(patch, cmap=plt.cm.gray, vmin=0, vmax=255)
    ax.set_xlabel(f"Lesion skin {i + 1}")

for i, patch in enumerate(health_patches):
    ax = fig.add_subplot(3, len(health_patches), len(health_patches) * 2 + i + 1)
    ax.imshow(patch, cmap=plt.cm.gray, vmin=0, vmax=255)
    ax.set_xlabel(f"Health skin {i + 1}")

fig.suptitle('Grey level co-occurrence matrix features', fontsize=14, y=1.05)
plt.tight_layout()
plt.show()