from PIL import Image

image= Image.open('bowling.gif')
new_image = image.resize((50,50))
new_image.save('resized_bowlingball.gif')