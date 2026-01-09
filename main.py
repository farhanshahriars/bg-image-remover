from PIL import Image
from rembg import remove

imgFile = Image.open("img.jpg")
outputFile = remove(imgFile)
outputFile.save("img_trns.png")
