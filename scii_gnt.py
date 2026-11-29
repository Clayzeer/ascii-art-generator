from PIL import Image
import numpy as np

def sc_gnt():
    s_file = input('Введите путь до изображения:')
    simvols = " .,:;!+*ox%#@"
    result = ''

    img = Image.open(s_file)

    img = img.resize((45, 20))
    img = img.convert('L')
    pixel = img.getpixel((5, 10))

    conv = np.array(img)

    for i in range(conv.shape[0]):
        stroka = ''
        for j in range(conv.shape[1]):
            pixel = conv[i, j]
            index = int(pixel / 255 * (len(simvols)) - 1)
            simvol = simvols[index]
            stroka += simvol
        
        result += stroka + '\n'
    
    return(result)