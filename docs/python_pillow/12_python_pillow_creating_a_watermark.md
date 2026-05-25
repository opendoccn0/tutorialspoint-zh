# Python Pillow - 创建水印

* * *

您已经注意到，一些在线照片带有水印。水印绝对是保护图像免遭滥用的更好方法之一。此外，建议在将创意照片分享到社交媒体之前为它们添加水印，以防止被滥用。

水印通常是覆盖在照片上的一些文本或徽标，用于标识照片的拍摄者或照片的所有者。

Pillow包允许我们为您的图像添加水印。为了向图像添加水印，我们需要Pillow 包中的**“Image”**、**“ImageDraw”**和**“ImageFont”模块。**

“ImageDraw”模块添加了在新图像或现有图像上绘制 2D 图形的功能。“ImageFont”模块用于加载位图、TrueType 和 OpenType 字体文件。

### 例子

以下Python程序演示了如何使用Python Pillow向图像添加水印 -

```
#Import required Image library
from PIL import Image, ImageDraw, ImageFont

#Create an Image Object from an Image
im = Image.open('images/boy.jpg')
width, height = im.size

draw = ImageDraw.Draw(im)
text = "sample watermark"

font = ImageFont.truetype('arial.ttf', 36)
textwidth, textheight = draw.textsize(text, font)

# calculate the x,y coordinates of the text
margin = 10
x = width - textwidth - margin
y = height - textheight - margin

# draw watermark in the bottom right corner
draw.text((x, y), text, font=font)
im.show()

#Save watermarked image
im.save('images/watermark.jpg')

```

### 输出

假设以下是位于 image 文件夹中的输入图像**boy.jpg 。**

![男生](img/9835d79392ee43c13345984865c79a2c.png)

执行上述程序后，如果观察输出文件夹，您可以看到生成的带有水印的 watermark.jpg 文件，如下所示 -

![水印](img/b193d1a410322b1cd571e589fefc586d.png)