#Visualize the provided images: ‘coins.jpg’ and ‘astronaut.jpg’.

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

def open_image(filepath, image_name):
    filename = os.path.join(filepath, image_name)
    image = io.imread(filename)
    return image

def vis_image(image):

    #Check the size of the image with “.shape”, the type of the image with “.dtype” and access the intensity level for a
    # random pixel of the image with “[1,100,1]”. Use the following code and observe this information for the “coins” and
    # “astronaut” images.
    print(image.shape)
    print(image.dtype)
    if image.shape == 3:
        print(image[1, 100, 1])
    else:
        print(image[1, 100])

    #Visualize the image with either the “io.imshow” or the “plt.imshow” commands.
    io.imshow(image)
    io.show()
    return image

##TASK 2

#Convert the “coins” and “astronaut” images to grayscale.
def make_grey(image):
    grayscale = rgb2gray(image)
    io.imshow(grayscale)
    io.show()
    print(grayscale.shape)
    print(grayscale.dtype)
    return grayscale

#Explain what happens with the dtype and size of each image before and after the conversion.

"""
The icons image give an error because is already grey, but the function requires a 3-dimensional array
The shape loses the third dimension while type goes from uint8 to float64.
Y(float64) = 0.2125 R + 0.7154 G + 0.0721 B
"""

##TASK 3

def reshape_resize_image(image):
    for i in [0.25, 0.5, 0.75]:
        image_rescaled = rescale(image, i, anti_aliasing=False)
        io.imshow(image_rescaled)
        io.show()

    image_resized = resize(image, (image.shape[0] // 6, image.shape[1] // 6),
                           anti_aliasing=True)
    io.imshow(image_resized)
    io.show()

    return image_rescaled, image_resized


"""
In rescaling, the lower the factor the blurrier the image. 
In resizing, the higher the width and height, the blurrier the image. 
"""

##TASK 4

def segm_image(gray_image):
    ax = plt.hist(gray_image.ravel(), bins=256)
    t = 135 #135 for coins, but in astronaut it is difficult to isolate astronaut from the background
    binary = gray_image < t
    fig, ax = plt.subplots()
    plt.imshow(binary, cmap="gray")
    plt.show()


image_coins = open_image("/Users/sofiaplazzi/Desktop/Programming for ML/Lab4","coins.jpg")
image_astronaut = open_image("/Users/sofiaplazzi/Desktop/Programming for ML/Lab4","astronaut.jpg")

vis_image(image_coins)
vis_image(image_astronaut)

"""grayscale_coins = make_grey(image_coins)"""
grayscale_astronaut = make_grey(image_astronaut)

reshape_resize_image(image_coins)
reshape_resize_image(grayscale_astronaut)

segm_image(image_coins)
segm_image(grayscale_astronaut)

##TASK 5
#apply the template matching algorithm.

image = data.coins()
coin = image[170:220, 75:130]
result = match_template(image, coin)
ij = np.unravel_index(np.argmax(result), result.shape)
x, y = ij[::-1]
fig = plt.figure(figsize=(8, 3))
ax1 = plt.subplot(1, 3, 1)
ax2 = plt.subplot(1, 3, 2)
ax3 = plt.subplot(1, 3, 3, sharex=ax2, sharey=ax2)
ax1.imshow(coin, cmap=plt.cm.gray)
ax1.set_axis_off()
ax1.set_title('template')
ax2.imshow(image, cmap=plt.cm.gray)
ax2.set_axis_off()
ax2.set_title('image')
# highlight matched region
hcoin, wcoin = coin.shape
rect = plt.Rectangle((x, y), wcoin, hcoin, edgecolor='r', facecolor='none')
ax2.add_patch(rect)
ax3.imshow(result)
ax3.set_axis_off()
ax3.set_title('`match_template`\nresult')
# highlight matched region
ax3.autoscale(False)
ax3.plot(x, y, 'o', markeredgecolor='r', markerfacecolor='none', markersize=10)
plt.show()

"""
Explain result: template_match (it used the normalized cross correlation) finds the corresponding part of the image that 
better matches the template image (in this case "coin").
"""
##TASK 6

"""
Reference: https://www.ijcaonline.org/archives/volume153/number10/swaroop-2016-ijca-912165.pdf
"""

# Load the images
image = data.coins()
coin = image[170:220, 75:130]

# Check if it's already grey
# If not, convert it in grey scale using  "Open Source Computer Vision Library"
if len(image.shape) == 3:
    image = make_grey(image)
if len(coin.shape) == 3:
    coin = make_grey(coin)

# Perform normalized cross-correlation using OpenCV
"""result = cv2.matchTemplate(image, coin, cv2.TM_CCOEFF_NORMED)
print(result)"""

# Get the dimensions of the images
image_h, image_w = image.shape
coin_h, coin_w = coin.shape

# Initialize the result matrix with zeros
result = np.zeros((image_h - coin_h + 1, image_w - coin_w + 1))

# Calculate the total number of pixels in the coin template
N = coin_h * coin_w

"""
Standard cross-correlation didn't success.
correlation = np.sum(area * coin)
"""

# Perform normalized cross-correlation without built-in functions
# All possible position within the image
for y in range(image_h - coin_h + 1):
    for x in range(image_w - coin_w + 1):
        # Extract the area from the image
        # Template and area need to be of the same dimensions as stated in the paper
        area = image[y:y + coin_h, x:x + coin_w]

        # Calculate the normalized cross-correlation manually
        # Formula: 1 /Nσ1σ2σ ∑u,v [(Image1u,v −Image1) × Image2u,v −Image2]
        correlation = (1 / N) * np.sum((area - np.mean(area)) * (coin - np.mean(coin)))

        # Store the result in the result matrix
        result[y, x] = correlation


# Get y1, x1 where the correlation is maximum
y1, x1 = np.unravel_index(np.argmax(result), result.shape)

# Draw rectangles around the found patterns
fig = plt.figure(figsize=(8, 3))
ax1 = plt.subplot(1, 3, 1)
ax2 = plt.subplot(1, 3, 2)
ax3 = plt.subplot(1, 3, 3, sharex=ax2, sharey=ax2)
ax1.imshow(coin, cmap=plt.cm.gray)
ax1.set_axis_off()
ax1.set_title('template')
ax2.imshow(image, cmap=plt.cm.gray)
ax2.set_axis_off()
ax2.set_title('image')
# Highlight matched region
rect = plt.Rectangle((x1, y1), coin_w, coin_h, edgecolor='r', facecolor='none')
ax2.add_patch(rect)
ax3.imshow(result, cmap=plt.cm.jet)  # Use a colormap for visualization
ax3.set_axis_off()
ax3.set_title('Normalized Cross-Correlation\nresult')
# highlight matched region
ax3.autoscale(False)
ax3.plot(x1, y1, 'o', markeredgecolor='r', markerfacecolor='none', markersize=10)
plt.show()


##CROSS CORRELATION

# Load the images
image = data.coins()
coin = image[170:220, 75:130]

# Check if it's already grey
# If not, convert it in grey scale using  "Open Source Computer Vision Library"
if len(image.shape) == 3:
    image = make_grey(image)
if len(coin.shape) == 3:
    coin = make_grey(coin)

# Perform normalized cross-correlation using OpenCV
"""result = cv2.matchTemplate(image, coin, cv2.TM_CCOEFF_NORMED)
print(result)"""

# Get the dimensions of the images
image_h, image_w = image.shape
coin_h, coin_w = coin.shape

# Initialize the result matrix with zeros
result = np.zeros((image_h - coin_h + 1, image_w - coin_w + 1))

"""
Standard cross-correlation didn't success.
correlation = np.sum(area * coin)
"""

# Perform normalized cross-correlation without built-in functions
# All possible position within the image
for y in range(image_h - coin_h + 1):
    for x in range(image_w - coin_w + 1):
        # Extract the area from the image
        # Template and area need to be of the same dimensions as stated in the paper
        area = image[y:y + coin_h, x:x + coin_w]

        # Calculate the normalized cross-correlation manually
        # Formula: 1 /Nσ1σ2σ ∑u,v [(Image1u,v −Image1) × Image2u,v −Image2]
        correlation = np.sum(area * coin)

        # Store the result in the result matrix
        result[y, x] = correlation


# Get y1, x1 where the correlation is maximum
y1, x1 = np.unravel_index(np.argmax(result), result.shape)

# Draw rectangles around the found patterns
fig = plt.figure(figsize=(8, 3))
ax1 = plt.subplot(1, 3, 1)
ax2 = plt.subplot(1, 3, 2)
ax3 = plt.subplot(1, 3, 3, sharex=ax2, sharey=ax2)
ax1.imshow(coin, cmap=plt.cm.gray)
ax1.set_axis_off()
ax1.set_title('template')
ax2.imshow(image, cmap=plt.cm.gray)
ax2.set_axis_off()
ax2.set_title('image')
# Highlight matched region
rect = plt.Rectangle((x1, y1), coin_w, coin_h, edgecolor='r', facecolor='none')
ax2.add_patch(rect)
ax3.imshow(result, cmap=plt.cm.jet)  # Use a colormap for visualization
ax3.set_axis_off()
ax3.set_title('Normalized Cross-Correlation\nresult')
# highlight matched region
ax3.autoscale(False)
ax3.plot(x1, y1, 'o', markeredgecolor='r', markerfacecolor='none', markersize=10)
plt.show()