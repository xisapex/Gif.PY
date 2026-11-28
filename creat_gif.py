import imageio.v3 as iio

filenames = ['CR7.JPG', 'cr7_2.jpg',]
images = []

for filename in filenames:
  images.append(iio.imread(filename))

iio.imwrite('CR7.gif', images, duration=500, loop=0)
