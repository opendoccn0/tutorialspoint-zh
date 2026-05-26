# OpenCV Python - 图像阈值

在数字图像处理中，阈值处理是基于像素强度阈值创建二值图像的过程。阈值处理将前景像素与背景像素分开。

OpenCV 提供了执行`简单`、`自适应`和`Otsu`阈值的函数。

在简单阈值处理中，所有值小于阈值的像素都设置为零，其余为最大像素值。这是最简单的阈值形式。

`cv2.threshold()`函数具有以下定义。

```python
cv2.threshold(src, thresh, maxval, type[, dst]) -> retval, dst
```

## 参数

图像阈值处理的参数如下：

*   `src`：输入数组。
*   `dst`：相同大小的输出数组。
*   `thresh`：阈值。
*   `maxval`：最大值。
*   `type`：阈值类型。

## 阈值类型

其他类型的阈值列举如下：

| 编号 | 类型与功能 |
| :--- | :--- |
| 1 | `cv.THRESH_BINARY`：如果 `src(x,y) > thresh`，则 `dst(x,y) = maxval`；否则为 0。 |
| 2 | `cv.THRESH_BINARY_INV`：如果 `src(x,y) > thresh`，则 `dst(x,y) = 0`；否则为 `maxval`。 |
| 3 | `cv.THRESH_TRUNC`：如果 `src(x,y) > thresh`，则 `dst(x,y) = thresh`；否则为 `src(x,y)`。 |
| 4 | `cv.THRESH_TOZERO`：如果 `src(x,y) > thresh`，则 `dst(x,y) = src(x,y)`；否则为 0。 |
| 5 | `cv.THRESH_TOZERO_INV`：如果 `src(x,y) > thresh`，则 `dst(x,y) = 0`；否则为 `src(x,y)`。 |

这些阈值类型根据下图对输入图像进行操作：

![临界点](img/ab421c780f23ba105203ca76e7f74477.png)

`threshold()`函数返回使用的阈值和阈值图像。

以下程序通过将阈值设置为 127，从原始图像生成灰度值从 255 到 0 的梯度的二值图像。

## 例子

使用 Matplotlib 库并排绘制原始阈值二值图像和生成的阈值二值图像。

```python
import cv2 as cv
import numpy as np
from matplotlib import pyplot as plt
img = cv.imread('gradient.png',0)
ret,img1 = cv.threshold(img,127,255,cv.THRESH_BINARY)

plt.subplot(2,3,1),plt.imshow(img,'gray',vmin=0,vmax=255)
plt.title('Original')
plt.subplot(2,3,2),plt.imshow(img1,'gray',vmin=0,vmax=255)
plt.title('Binary')
plt.show()
```

## 输出

![阈值二进制](img/53e31be367e8ad4e7214f07b6f5faa8f.png)

自适应阈值根据像素周围的小区域确定像素的阈值。因此，同一图像的不同区域获得不同的阈值。这可以为具有不同照明的图像提供更好的结果。

`cv2.adaptiveThreshold()`方法采用以下输入参数：

```python
cv.adaptiveThreshold(src, maxValue, adaptiveMethod, thresholdType, blockSize, C[, dst]) -> dst
```

`adaptiveMethod`有以下枚举值：

*   `cv.ADAPTIVE_THRESH_MEAN_C`：阈值是邻域区域的平均值减去常数 `C`。
*   `cv.ADAPTIVE_THRESH_GAUSSIAN_C`：阈值是邻域值的高斯加权和减去常数 `C`。

## 例子

在下面的示例中，原始图像（`messi.jpg`）应用了均值和高斯自适应阈值。

```python
import cv2 as cv
import numpy as np
from matplotlib import pyplot as plt
img = cv.imread('messi.jpg',0)
img = cv.medianBlur(img,5)
th1 = cv.adaptiveThreshold(img,255,cv.ADAPTIVE_THRESH_MEAN_C,\
   cv.THRESH_BINARY,11,2)
th2 = cv.adaptiveThreshold(img,255,cv.ADAPTIVE_THRESH_GAUSSIAN_C,\
   cv.THRESH_BINARY,11,2)
titles = ['Original', 'Mean Thresholding', 'Gaussian Thresholding']
images = [img, th1, th2]
for i in range(3):
   plt.subplot(2,2,i+1),plt.imshow(images[i],'gray')
   plt.title(titles[i])
   plt.xticks([]),plt.yticks([])
plt.show()
```

## 输出

使用 matplotlib 绘制原始和自适应阈值二进制图像，如下所示：

![自适应阈值二进制](img/199163dea91ff7628cef2858eb37182d.png)

## 例子

OTSU 算法根据图像直方图自动确定阈值。除了 `THRESH_BINARY` 标志之外，我们还需要传递 `cv.THRESH_OTSU` 标志。

```python
import cv2 as cv
import numpy as np
from matplotlib import pyplot as plt
img = cv.imread('messi.jpg',0)
# global thresholding
ret1,img1 = cv.threshold(img,127,255,cv.THRESH_BINARY)
# Otsu's thresholding
ret2,img2 = cv.threshold(img,0,255,cv.THRESH_BINARY+cv.THRESH_OTSU)
plt.subplot(2,2,1),plt.imshow(img,'gray',vmin=0,vmax=255)
plt.title('Original')
plt.subplot(2,2,2),plt.imshow(img1,'gray')
plt.title('Binary')
plt.subplot(2,2,3),plt.imshow(img2,'gray')
plt.title('OTSU')
plt.show()
```

## 输出

matplotlib 的绘图结果如下：

![图像直方图](img/ea164e3e1836b1d3dab04928b4fa2059.png)