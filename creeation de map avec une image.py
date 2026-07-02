from PIL import Image
import numpy as np

def convert_to_black_and_white(image_path, output_path, threshold=128):
    """
    Convertit une image en noir et blanc.
    
    Args:
        image_path (str): Chemin vers l'image d'entrée.
        output_path (str): Chemin pour sauvegarder l'image en noir et blanc.
        threshold (int): Seuil pour la conversion noir/blanc (0-255).
    """
    image = Image.open(image_path).convert('L')  # Convertit en niveaux de gris
    # Applique le seuil pour obtenir une image binaire
    bw_image = image.point(lambda p: 255 if p > threshold else 0)
    bw_image.save(output_path)
    return np.array(bw_image)  # Retourne l'image sous forme de tableau numpy

def count_adjacent_black_pixels(bw_array):
    """
    Compte le nombre de pixels noirs dans le voisinage 8-connexe + pixel central.
    
    Args:
        bw_array (numpy.ndarray): Tableau numpy représentant l'image binaire.
        
    Returns:
        numpy.ndarray: Tableau avec les comptes de pixels noirs dans le voisinage.
    """
    height, width = bw_array.shape
    result = np.zeros_like(bw_array)
    
    for y in range(height):
        for x in range(width):
            count = 0
            # Vérifie les 8 pixels adjacents + le pixel central
            for dy in [-1, 0, 1]:
                for dx in [-1, 0, 1]:
                    ny, nx = y + dy, x + dx
                    if 0 <= ny < height and 0 <= nx < width:
                        if bw_array[ny, nx] == 0:  # Pixel noir
                            count += 1
            result[y, x] = count
    return result

def save_to_file(data, output_file):
    """
    Sauvegarde les données dans un fichier texte.
    
    Args:
        data (numpy.ndarray): Données à sauvegarder.
        output_file (str): Chemin du fichier de sortie.
    """
    with open(output_file, 'w') as f:
        for row in data:
            # Convertit chaque ligne en chaîne de caractères
            line = ' '.join(map(str, row)) + '\n'
            f.write(line)

# Exemple d'utilisation
if __name__ == "__main__":
    # 1. Convertir l'image en noir et blanc
    bw_image_array = convert_to_black_and_white('image-removebg-preview.png', 'image-removebg-preview.png')
    
    # 2. Compter les pixels noirs adjacents
    adjacent_counts = count_adjacent_black_pixels(bw_image_array)
    
    # 3. Sauvegarder les résultats dans un fichier
    save_to_file(adjacent_counts, 'Test10.txt')
    
    print("Traitement terminé. Résultats sauvegardés.")