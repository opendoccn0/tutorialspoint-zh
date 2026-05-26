# Python Pillow - 裁剪图像

裁剪是图像处理的重要操作之一，用于删除图像中不需要的部分以及向图像添加所需的特征。它在网络应用程序中广泛使用，用于上传图像。

Pillow中图像类的`crop()`函数要求将部分裁剪为矩形。要从图像中裁剪的矩形部分被指定为四元素元组，并返回已裁剪的图像的矩形部分作为图像对象。

## 例子

以下示例演示了如何使用 python Pillow 旋转图像 -

```python
#Import required Image library
from PIL import Image

#Create an Image Object from an Image
im = Image.open('images/elephant.jpg')

#Display actual image
im.show()

#left, upper, right, lower
#Crop
cropped = im.crop((1,2,300,300))

#Display the cropped portion
cropped.show()

#Save the cropped image
cropped.save('images/croppedBeach1.jpg')
```

## 输出

如果将上述程序保存为`Example.py`并执行，它将使用标准`PNG`显示实用程序显示原始图像和裁剪后的图像，如下所示 -

**原图** ![原图5](img/e8e67036d58952b4369cb5268c2da03d.png)

**裁剪图像** ![裁剪图像](img/b6de332490f7359db01386084b8a98a1.png)