# Python Pillow - 向图像添加滤镜

* * *

ImageFilter**模块**包含一组预定义过滤器的定义，我们将其与**Image.filter()**方法一起使用。这些滤镜用于改变图像的外观和感觉。

### 例子

下面的例子是过滤图像 -

```
from PIL import Image, ImageFilter

im = Image.open('jungleSaf2.jpg')

im1 = im.filter(ImageFilter.BLUR)
im1.show()

im2 = im.filter(ImageFilter.MinFilter(3))
im2.show()

im3 = im.filter(ImageFilter.MinFilter) # same as MinFilter(3)
im3.show()

```

在上面的程序中，我们使用了**MinFilter()**方法，该方法用于创建最小过滤器。它选择给定大小的窗口中的最低像素值。

```
ImageFilter.MinFilter(size=3)

```

在哪里，

**size** - 内核大小，以像素为单位。

### 输出

如果保存并执行上述程序，它会使用标准 PNG 显示实用程序显示原始图像、模糊图像以及带有 MinFilter 的模糊图像，如下所示 -

**原始图像**

![原始图像](img/571bd394b786e1a1cc1e0b583753d73f.png)

**图像模糊**

![模糊的图像6](img/b2bcab34181d00918e85705418aa3c76.png)

**使用迷你滤镜模糊图像**

![使用迷你滤镜模糊图像](img/9c68f32d46513dea95ac341cfddb87e0.png)

## 过滤器

当前版本的Pillow库提供了下面提到的一组预定义图像增强过滤器。

*   模糊

*   轮廓

*   细节

*   边缘_增强

*   EDGE_ENHANCE_MORE

*   浮雕

*   寻找边缘

*   锐化

*   光滑的

*   平滑_更多

### 例子

以下 python 示例在图像上应用模糊滤镜，保存它并使用标准 PNG 显示实用程序显示它 -

```
#Import required image modules
from PIL import Image, ImageFilter

#Import all the enhancement filter from pillow

from PIL.ImageFilter import (
   BLUR, CONTOUR, DETAIL, EDGE_ENHANCE, EDGE_ENHANCE_MORE,
   EMBOSS, FIND_EDGES, SMOOTH, SMOOTH_MORE, SHARPEN
)

#Create image object
img = Image.open('images/cat.jpg')
#Applying the blur filter
img1 = img.filter(BLUR)
img1.save('images/ImageFilter_blur.jpg')
img1.show()

```

### 输出

![图像过滤器](img/6aa1fd828ede5c2ad76477bb4a9d31b4.png)

以同样的方式，您可以向**image.filter()**方法传递以下任何参数来获取相应的输出 -

*   轮廓

*   细节

*   边缘_增强

*   EDGE_ENHANCE_MORE

*   浮雕

*   寻找边缘

*   光滑的

*   平滑_更多

*   锐化

## Python img.filter(CONTOUR) 方法

以下 python 示例将 CONTOUR 过滤器应用于给定图像。

### 例子

```
#Import required image modules
from PIL import Image, ImageFilter

#Import all the enhancement filter from pillow
from PIL.ImageFilter import (
   BLUR, CONTOUR, DETAIL, EDGE_ENHANCE, EDGE_ENHANCE_MORE,
   EMBOSS, FIND_EDGES, SMOOTH, SMOOTH_MORE, SHARPEN
)
#Create image object
img = Image.open('images/cat.jpg')
#Applying the blur filter
img1 = img.filter(CONTOUR)
img1.save('images/ImageFilter_blur.jpg')
img1.show()

```

### 输出

如果保存并执行上述程序，它将显示原始图像和使用标准 PNG 显示实用程序的过滤图像，如下所示 -

**原图**

![原始图像](img/571bd394b786e1a1cc1e0b583753d73f.png)

**过滤后的图像**

![过滤图像](img/fdfd28be838cad0f74db303203aa0a00.png)

## Python img.filter(DETAIL) 方法

以下 python 示例将 DETAIL 过滤器应用于给定图像。

### 例子

```
#Import required image modules
from PIL import Image, ImageFilter

#Import all the enhancement filter from pillow
from PIL.ImageFilter import (
   BLUR, CONTOUR, DETAIL, EDGE_ENHANCE, EDGE_ENHANCE_MORE,
   EMBOSS, FIND_EDGES, SMOOTH, SMOOTH_MORE, SHARPEN
)
#Create image object
img = Image.open('images/cat.jpg')
#Applying the blur filter
img1 = img.filter(DETAIL)
img1.save('images/ImageFilter_blur.jpg')
img1.show()

```

### 输出

如果保存并执行上述程序，它将显示原始图像和使用标准 PNG 显示实用程序的过滤图像，如下所示 -

**原图**

![原图](img/571bd394b786e1a1cc1e0b583753d73f.png)

**过滤后的图像**

![过滤后的图像1](img/7b23e5c59b427cf9ad4a7ef7a9f5421d.png)

## Python img.filter(EDGE_ENHANCE) 方法

以下 python 示例将 EDGE_ENHANCE 过滤器应用于给定图像 -

### 例子

```
#Import required image modules
from PIL import Image, ImageFilter

#Import all the enhancement filter from pillow
from PIL.ImageFilter import (
   BLUR, CONTOUR, DETAIL, EDGE_ENHANCE, EDGE_ENHANCE_MORE,
   EMBOSS, FIND_EDGES, SMOOTH, SMOOTH_MORE, SHARPEN
)
#Create image object
img = Image.open('images/cat.jpg')
#Applying the blur filter
img1 = img.filter(EDGE_ENHANCE)
img1.save('images/ImageFilter_blur.jpg')
img1.show()

```

### 输出

如果保存并执行上述程序，它将显示原始图像和使用标准 PNG 显示实用程序的过滤图像，如下所示 -

**原图**

![原始图像](img/571bd394b786e1a1cc1e0b583753d73f.png)

**过滤后的图像**

![过滤后的图像2](img/cc3bc72cf571ee99396884b7f96a4a82.png)

## Python img.filter(EDGE_ENHANCE_MORE) 方法

以下 python 示例将 EDGE_ENHANCE_MORE 过滤器应用于给定图像。

### 例子

```
#Import required image modules
from PIL import Image, ImageFilter

#Import all the enhancement filter from pillow
from PIL.ImageFilter import (
   BLUR, CONTOUR, DETAIL, EDGE_ENHANCE, EDGE_ENHANCE_MORE,
   EMBOSS, FIND_EDGES, SMOOTH, SMOOTH_MORE, SHARPEN
)
#Create image object
img = Image.open('images/cat.jpg')
#Applying the blur filter
img1 = img.filter(EDGE_ENHANCE_MORE)
img1.save('images/ImageFilter_blur.jpg')
img1.show()

```

### 输出

如果保存并执行上述程序，它将显示原始图像和使用标准 PNG 显示实用程序的过滤图像，如下所示 -

**原图**

![原始图像](img/571bd394b786e1a1cc1e0b583753d73f.png)

**过滤后的图像**

![过滤后的图像3](img/1abe86a741c86fc4c103042bf16e448e.png)

## Python img.filter(EMBOSS) 方法

以下 python 示例将 EMBOSS 过滤器应用于给定图像。

### 例子

```
#Import required image modules
from PIL import Image, ImageFilter

#Import all the enhancement filter from pillow
from PIL.ImageFilter import (
   BLUR, CONTOUR, DETAIL, EDGE_ENHANCE, EDGE_ENHANCE_MORE,
   EMBOSS, FIND_EDGES, SMOOTH, SMOOTH_MORE, SHARPEN
)
#Create image object
img = Image.open('images/cat.jpg')
#Applying the blur filter
img1 = img.filter(EMBOSS)
img1.save('images/ImageFilter_blur.jpg')
img1.show()

```

### 输出

如果保存并执行上述程序，它将显示原始图像和使用标准 PNG 显示实用程序的过滤图像，如下所示 -

**原图**

![原始图像](img/571bd394b786e1a1cc1e0b583753d73f.png)

**过滤后的图像**

![过滤后的图像4](img/4adc5d10a96f16cf2c584aa2f847f763.png)

## Python img.filter(FIND_EDGES) 方法

以下 python 示例将 FIND_EDGES 过滤器应用于给定图像。

### 例子

```
#Import required image modules
from PIL import Image, ImageFilter

#Import all the enhancement filter from pillow
from PIL.ImageFilter import (
   BLUR, CONTOUR, DETAIL, EDGE_ENHANCE, EDGE_ENHANCE_MORE,
   EMBOSS, FIND_EDGES, SMOOTH, SMOOTH_MORE, SHARPEN
)
#Create image object
img = Image.open('images/cat.jpg')
#Applying the blur filter
img1 = img.filter(FIND_EDGES)
img1.save('images/ImageFilter_blur.jpg')
img1.show()

```

### 输出

如果保存并执行上述程序，它将显示原始图像和使用标准 PNG 显示实用程序的过滤图像，如下所示 -

**原图**

![原始图像](img/571bd394b786e1a1cc1e0b583753d73f.png)

**过滤后的图像**

![过滤后的图像5](img/962a70734d29d6bb96c45f62c7638f93.png)

## Python img.filter(SMOOTH) 方法

以下 python 示例将 SMOOTH 过滤器应用于给定图像。

### 例子

```
#Import required image modules
from PIL import Image, ImageFilter

#Import all the enhancement filter from pillow
from PIL.ImageFilter import (
   BLUR, CONTOUR, DETAIL, EDGE_ENHANCE, EDGE_ENHANCE_MORE,
   EMBOSS, FIND_EDGES, SMOOTH, SMOOTH_MORE, SHARPEN
)
#Create image object
img = Image.open('images/cat.jpg')
#Applying the blur filter
img1 = img.filter(SMOOTH)
img1.save('images/ImageFilter_blur.jpg')
img1.show()

```

### 输出

如果保存并执行上述程序，它将显示原始图像和使用标准 PNG 显示实用程序的过滤图像，如下所示 -

**原图**

![原始图像](img/571bd394b786e1a1cc1e0b583753d73f.png)

**过滤后的图像**

![过滤后的图像6](img/8c3b4163a1ff4ca7dff407a3644d754a.png)

## Python img.filter(SHARPEN) 方法

以下 python 示例将 SHARPEN 过滤器应用于给定图像。

### 例子

```
#Import required image modules
from PIL import Image, ImageFilter

#Import all the enhancement filter from pillow
from PIL.ImageFilter import (
   BLUR, CONTOUR, DETAIL, EDGE_ENHANCE, EDGE_ENHANCE_MORE,
   EMBOSS, FIND_EDGES, SMOOTH, SMOOTH_MORE, SHARPEN
)
#Create image object
img = Image.open('images/cat.jpg')
#Applying the blur filter
img1 = img.filter(SHARPEN)
img1.save('images/ImageFilter_blur.jpg')
img1.show()

```

### 输出

如果保存并执行上述程序，它将显示原始图像和使用标准 PNG 显示实用程序的过滤图像，如下所示 -

**原图**

![原始图像](img/571bd394b786e1a1cc1e0b583753d73f.png)

**过滤后的图像**

![过滤后的图像7](img/0aab4818ac3ca5023b95da0f998c2b95.png)

以下 python 示例将 SHARPEN 过滤器应用于给定图像。

### 例子

```
#Import required image modules
from PIL import Image, ImageFilter
#Import all the enhancement filter from pillow
from PIL.ImageFilter import (
   BLUR, CONTOUR, DETAIL, EDGE_ENHANCE, EDGE_ENHANCE_MORE,
   EMBOSS, FIND_EDGES, SMOOTH, SMOOTH_MORE, SHARPEN
)
#Create image object
img = Image.open('images/cat.jpg')
#Applying the blur filter
img1 = img.filter(SHARPEN)
img1.save('images/ImageFilter_blur.jpg')
img1.show()

```

### 输出

如果保存并执行上述程序，它将显示原始图像和使用标准 PNG 显示实用程序的过滤图像，如下所示 -

**原图**

![原始图像](img/571bd394b786e1a1cc1e0b583753d73f.png)

**过滤后的图像**

![过滤后的图像8](img/6f7d9d5e15bea2734a9fc2fc88da8007.png)