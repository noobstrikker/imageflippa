from PIL import Image
image = Image.open("evil.png")
pixels = image.load()
Pixel_Coordinates = [(x,y)for x in range(image.size[0]) for y in range(image.size[1])] 
for x,y in Pixel_Coordinates:
        red, green, blue, alpha = pixels[x, y]
        
        red = 255-red
        blue = 255-blue
        green = 255-green
        pixels[x, y] = (red, green, blue, alpha)
image.save("evil2.png")