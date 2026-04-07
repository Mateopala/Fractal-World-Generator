import numpy as np
import matplotlib.pyplot as plt

def mandelbrot(x, y, max_iter):
    c = complex(x, y)
    z = 0
    for i in range(max_iter):
        z = z*z + c
        if abs(z) > 2:
            return i
    return max_iter

def generate(width, height, max_iter):
    image = np.zeros((height, width))
    for x in range(width):
        for y in range(height):
            real = (x - width/2) * 4 / width
            imag = (y - height/2) * 4 / height
            image[y, x] = mandelbrot(real, imag, max_iter)
    return image

img = generate(800, 800, 50)

plt.imshow(img, cmap='inferno')
plt.colorbar()
plt.title("Fractal Mandelbrot")
plt.show()