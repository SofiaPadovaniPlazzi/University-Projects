import skimage
import os
import matplotlib.pyplot as plt
from skimage.color import rgb2gray
from skimage import io
from skimage.transform import rescale, resize
import numpy as np
from skimage.exposure import histogram
from skimage.util import img_as_ubyte
import matplotlib.pyplot as plt
from skimage import data
from skimage.feature import match_template

def make_grey(image):
    grayscale = rgb2gray(image)
    #io.imshow(grayscale)
    #io.show()
    print(grayscale.shape)
    print(grayscale.dtype)
    return grayscale

def plot_template_matching_images(input_image, template, corr_matrix, y_loc, x_loc, text):

    # Draw rectangles around the found patterns
    temp_h, temp_w = template.shape
    fig = plt.figure(figsize=(8, 3))
    ax1 = plt.subplot(1, 3, 1)
    ax2 = plt.subplot(1, 3, 2)
    ax3 = plt.subplot(1, 3, 3, sharex=ax2, sharey=ax2)
    ax1.imshow(template, cmap=plt.cm.gray)
    ax1.set_axis_off()
    ax1.set_title('template')
    ax2.imshow(input_image, cmap=plt.cm.gray)
    ax2.set_axis_off()
    ax2.set_title('image')
    # Highlight matched region
    rect = plt.Rectangle((x_loc, y_loc), temp_w, temp_h, edgecolor='r', facecolor='none')
    ax2.add_patch(rect)
    ax3.imshow(corr_matrix, cmap=plt.cm.jet)  # Use a colormap for visualization
    ax3.set_axis_off()
    ax3.set_title(text)
    # highlight matched region
    ax3.autoscale(False)
    ax3.plot(x_loc, y_loc, 'o', markeredgecolor='r', markerfacecolor='none', markersize=10)


def calculate_cross_correlation(input_image, template):
    # Initialize the result matrix with zeros
    image_h, image_w = input_image.shape
    coin_h, coin_w = template.shape
    result = np.zeros((image_h - coin_h + 1, image_w - coin_w + 1))
    # Calculate the total number of pixels in the coin template
    N = coin_h * coin_w
    """
    Standard cross-correlation didn't success.
    correlation = np.sum(area * coin)
    """
    # Initialize the result matrix with zeros

    # Perform normalized cross-correlation without built-in functions
    # All possible position within the image
    for y in range(image_h - coin_h + 1):
        for x in range(image_w - coin_w + 1):
            # Extract the area from the image
            # Template and area need to be of the same dimensions as stated in the paper
            area = input_image[y:y + coin_h, x:x + coin_w]

            # Calculate the normalized cross-correlation manually
            # Formula: 1 /Nσ1σ2σ ∑u,v [(Image1u,v −Image1) × Image2u,v −Image2]
            correlation = (1 / N) * np.sum((area - np.mean(area)) * (template - np.mean(template)))

            # Store the result in the result matrix
            result[y, x] = correlation


    # Get y1, x1 where the correlation is maximum
    y1, x1 = np.unravel_index(np.argmax(result), result.shape)
    return y1, x1, result


def calculate_std_Cross_correlation(input_image, template):
    """
    Standard cross-correlation didn't success.
    correlation = np.sum(area * coin)
    """
    image_h, image_w = input_image.shape
    coin_h, coin_w = template.shape
    result = np.zeros((image_h - coin_h + 1, image_w - coin_w + 1))
    # Perform normalized cross-correlation without built-in functions
    # All possible position within the image
    for y in range(image_h - coin_h+1):
        for x in range(image_w - coin_w+1):
            # Extract the area from the image
            # Cross-correlation (Image1, Image2) = ΣImage1 u,v ×u,vImage2 u,v .
            small_area = input_image[y:coin_h+y, x:coin_w+x]
            product = np.multiply(small_area, template)
            correlation = np.sum(product)

            # Store the result in the result matrix
            result[y, x] = correlation

    # Get y1, x1 where the correlation is maximum
    y1, x1 = np.unravel_index(np.argmax(result), result.shape)
    return y1, x1, result


##SAD

def calculate_sad(input_image, template):
    """
    Sum of absolute difference
    """
    image_h, image_w = input_image.shape
    coin_h, coin_w = template.shape
    result = np.zeros((image_h - coin_h + 1, image_w - coin_w + 1))
    # Perform normalized cross-correlation without built-in functions
    # All possible position within the image
    for y in range(image_h - coin_h+1):
        for x in range(image_w - coin_w+1):
            # Extract the area from the image
            # SAD a,b =ΣΣ [S (a+k,b+l) −T (k,l)].
            small_area = input_image[y:coin_h+y, x:coin_w+x]
            product = np.subtract(small_area, template)
            correlation = np.sum(product)

            # Store the result in the result matrix
            result[y, x] = correlation

    # Get y1, x1 where the correlation is maximum
    y1, x1 = np.unravel_index(np.argmin(result), result.shape)
    return y1, x1, result


##SSD

def calculate_ssd(input_image, template):
    """
    Sum of squared difference
    """
    image_h, image_w = input_image.shape
    coin_h, coin_w = template.shape
    result = np.zeros((image_h - coin_h + 1, image_w - coin_w + 1))
    # Perform normalized cross-correlation without built-in functions
    # All possible position within the image
    for y in range(image_h - coin_h+1):
        for x in range(image_w - coin_w+1):
            # Extract the area from the image
            # SAD a,b =ΣΣ [S (a+k,b+l) −T (k,l)].
            small_area = input_image[y:coin_h+y, x:coin_w+x]
            product = np.subtract(small_area, template)
            product = np.multiply(product, product)
            correlation = np.sum(product)

            # Store the result in the result matrix
            result[y, x] = correlation

    # Get y1, x1 where the correlation is maximum
    y1, x1 = np.unravel_index(np.argmin(result), result.shape)

    return y1, x1, result



def analyze_template_matching(image, template):

    # Check if it's already grey
    # If not, convert it in grey scale using  "Open Source Computer Vision Library"
    if len(image.shape) == 3:
        image = make_grey(image)
    if len(template.shape) == 3:
        template = make_grey(template)

    y, x, corr = calculate_cross_correlation(image, template)
    plot_template_matching_images(image, template, corr, y, x, 'Standard Cross-Correlation')

    y, x, corr = calculate_std_Cross_correlation(image, template)
    plot_template_matching_images(image, template, corr, y, x, 'Cross-Correlation')

    y, x, corr = calculate_sad(image, template)
    plot_template_matching_images(image, template, corr, y, x, 'Standard Absolute Difference')

    y, x, corr = calculate_ssd(image, template)
    plot_template_matching_images(image, template, corr, y, x, 'Standard Squared Difference')

    plt.show()

# Load the images

coin = data.coins()
coin_template = coin[170:220, 75:130]
analyze_template_matching(coin, coin_template)

astronaut = data.astronaut()
astronaut_template = astronaut[63:170, 182:270]
analyze_template_matching(astronaut, astronaut_template)

grass = data.grass()
grass_template = grass[170:220, 75:130]
analyze_template_matching(grass, grass_template)

rocket = data.rocket()
rocket_template = rocket[116:397, 302:341]
analyze_template_matching(rocket, rocket_template)