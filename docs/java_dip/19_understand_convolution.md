# Java DIP - 理解卷积

* * *

卷积是两个函数 f 和 g 的数学运算。在这种情况下，函数 f 和 g 是图像，因为图像也是二维函数。

## 执行卷积

为了对图像执行卷积，需要执行以下步骤 -

*   仅翻转面罩（水平和垂直）一次。
*   将蒙版滑到图像上。
*   将相应元素相乘，然后相加。
*   重复此过程，直到计算出图像的所有值。

我们使用**OpenCV**函数**filter2D**将卷积应用于图像。**它可以在Imgproc**包下找到。其语法如下 -

```
filter2D(src, dst, depth , kernel, anchor, delta, BORDER_DEFAULT );

```

函数参数描述如下 -

| 先生。 | 论点和描述 |
| 1 | **源代码**这是源图像。 |
| 2 | **目的地**这是目的地图像。 |
| 3 | **深度**它是 dst 的深度。负值（例如-1）表示深度与源相同。 |
| 4 | **核心**就是通过图像来扫描的内核。 |
| 5 | **锚**它是锚点相对于其内核的位置。位置点（-1，-1）默认表示中心。 |
| 6 | **三角洲**它是在卷积过程中添加到每个像素的值。默认为 0。 |
| 7 | **BORDER_DEFAULT**我们默认这个值。 |

### 例子

以下示例演示了使用 Imgproc 类对灰度图像执行卷积。

```
import org.opencv.core.Core;
import org.opencv.core.CvType;
import org.opencv.core.Mat;

import org.opencv.highgui.Highgui;
import org.opencv.imgproc.Imgproc;

public class convolution {
   public static void main( String[] args ) {

      try {
         int kernelSize = 3;
         System.loadLibrary( Core.NATIVE_LIBRARY_NAME );

         Mat source = Highgui.imread("grayscale.jpg",  Highgui.CV_LOAD_IMAGE_GRAYSCALE);
         Mat destination = new Mat(source.rows(),source.cols(),source.type());

         Mat kernel = new Mat(kernelSize,kernelSize, CvType.CV_32F) {
            {
               put(0,0,0);
               put(0,1,0);
               put(0,2,0);

               put(1,0,0);
               put(1,1,1);
               put(1,2,0);

               put(2,0,0);
               put(2,1,0);
               put(2,2,0);
            }
         };

         Imgproc.filter2D(source, destination, -1, kernel);
         Highgui.imwrite("original.jpg", destination);

      } catch (Exception e) {
          System.out.println("Error:" + e.getMessage());
      }
   }
}

```

### 输出

在此示例中，我们将图像与以下过滤器（内核）进行卷积。该过滤器会产生原始图像 -

| 0 | 0 | 0 |
| 0 | 1 | 0 |
| 0 | 0 | 0 |

#### 原始图像

![了解卷积教程](img/cd3686863fd84192fdf54714895590d1.png)

#### 卷积图像

![了解卷积教程](img/cd3686863fd84192fdf54714895590d1.png)