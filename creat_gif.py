import imageio.v3 as iio
from PIL import Image
import numpy as np

filenames = ['CR7.JPG', 'cr7_2.jpg']
images = []

first_image = Image.open(filenames[0]).convert('RGB')
target_size = first_image.size

for filename in filenames:
  img = Image.open(filename).convert('RGB').resize(target_size)
  images.append(np.array(img))

iio.imwrite('CR7.gif', images, duration=500, loop=0)
