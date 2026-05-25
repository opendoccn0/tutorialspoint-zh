# Python Pillow - 在图像上写入文本

* * *

您可以通过传递文本位置、文本本身和文本颜色在图像上写入文本。我们可以将多个其他参数传递给此方法。

### 例子

```
from PIL import Image, ImageDraw

img = Image.open(beach1.jpg')
d1 = ImageDraw.Draw(img)
d1.text((28, 36), "Hello, TutorialsPoint!", fill=(255, 0, 0))
img.show()
img.save("images/image_text.jpg")

```

### 输入

![教程点](img/b7557edf468f66ffb8a9cfa0c030da52.png)

### 输出

如果将上述程序保存为Example.py并执行，它将在其上添加给定的文本，并使用标准PNG显示实用程序显示它，如下所示 -

![教程要点1](img/d2820c9318806abfe52c522f07373319.png)

## 选择字体

有多种方法可以选择用于在图像上书写的字体。我们可以通过将完整路径传递给函数来直接从系统加载字体，也可以使用 ImageFont 加载 TrueType 字体。

### 例子

```
from PIL import Image, ImageDraw, ImageFont

img = Image.open('images/logo.jpg')
d1 = ImageDraw.Draw(img)
myFont = ImageFont.truetype('E:/PythonPillow/Fonts/FreeMono.ttf', 40)
d1.text((0, 0), "Sample text", font=myFont, fill =(255, 0, 0))
img.show()
img.save("images/image_text.jpg")

```

### 输出

![教程要点2](img/b12dee985eba550abd0901b9110b0c12.png)