# Python Pillow - 调整图像大小

大多数数字图像是像素的二维平面，并且具有宽度和高度。`Pillow`库中的`Image`模块具有`size`属性。该元组由图像的宽度和高度作为其元素组成。要调整图像大小，您可以通过指定宽度和高度来调用`Pillow`图像类的`resize()`方法。

## 调整大小并保存调整后的图像

下面给出了调整大小和保存调整大小的图像的程序：

```python
#Import required Image library
from PIL import Image

#Create an Image Object from an Image
im = Image.open("images/cat.jpg")

#Display actual image
im.show()

#Make the new image half the width and half the height of the original image
resized_im = im.resize((round(im.size[0]*0.5), round(im.size[1]*0.5)))

#Display the resized imaged
resized_im.show()

#Save the cropped image
resized_im.save('resizedBeach1.jpg')
```

### 输出

如果将上述程序保存为`Example.py`并执行，它将使用标准PNG显示实用程序显示原始图像和调整大小的图像，如下所示：

**原始图像**

![原始图像](img/571bd394b786e1a1cc1e0b583753d73f.png)

**调整图像大小**

![调整大小的图像.jpg](img/2aec3a03c975364c1cb48837164db11c.png)