# Java DIP - 应用高斯滤波器

在本章中，我们将高斯滤波器应用于模糊图像的图像。我们将使用 OpenCV 函数 `GaussianBlur` 对图像应用高斯滤波器。它可以在 `Imgproc` 包下找到。其语法如下：

```
Imgproc.GaussianBlur(source, destination, Size, SigmaX);
```

函数参数描述如下：

| 序号 | 参数和描述 |
| :--- | :--- |
| 1 | `source` 这是源图像。 |
| 2 | `destination` 这是目的地图像。 |
| 3 | `Size` 它是高斯核大小。 |
| 4 | `SigmaX` 它是 X 方向上的高斯核标准差。 |

除了 `GaussianBlur` 方法之外，`Imgproc` 类还提供了其他方法。它们被简要描述：

| 序号 | 方法及说明 |
| :--- | :--- |
| 1 | `cvtColor(Mat src, Mat dst, int code, int dstCn)` 它将图像从一种颜色空间转换为另一种颜色空间。 |
| 2 | `dilate(Mat src, Mat dst, Mat kernel)` 它通过使用特定的结构元素来扩大图像。 |
| 3 | `equalizeHist(Mat src, Mat dst)` 它均衡灰度图像的直方图。 |
| 4 | `filter2D(Mat src, Mat dst, int depth, Mat kernel, Point anchor, double delta)` 它将图像与内核进行卷积。 |
| 5 | `GaussianBlur(Mat src, Mat dst, Size ksize, double sigmaX)` 它使用高斯滤波器模糊图像。 |
| 6 | `integral(Mat src, Mat sum)` 它计算图像的积分。 |

## 例子

以下示例演示了如何使用 `Imgproc` 类将高斯滤波器应用于图像。

```
import org.opencv.core.Core;
import org.opencv.core.CvType;
import org.opencv.core.Mat;
import org.opencv.core.Size;

import org.opencv.highgui.Highgui;
import org.opencv.imgproc.Imgproc;

public class Main {
   public static void main( String[] args ) {

      try {
         System.loadLibrary( Core.NATIVE_LIBRARY_NAME );

         Mat source = Highgui.imread("digital_image_processing.jpg",
         Highgui.CV_LOAD_IMAGE_COLOR);

         Mat destination = new Mat(source.rows(),source.cols(),source.type());
         Imgproc.GaussianBlur(source, destination,new Size(45,45), 0);
         Highgui.imwrite("Gaussian45.jpg", destination);

      } catch (Exception e) {
         System.out.println("Error:" + e.getMessage());
      }
   }
}
```

## 输出

当您执行给定的代码时，会看到以下输出：

### 原始图像

![应用高斯滤波器教程](img/97315114c68e7adc8d078bf633e6c98f.png)

当该原始图像与大小为 11 和 45 的高斯滤波器进行卷积时，可以看到以下输出。

### 尺寸为 11 的高斯滤波器

![应用高斯滤波器教程](img/a9c7ef3658b0429332174b73cb112300.png)

### 尺寸为 45 的高斯滤波器

![应用高斯滤波器教程](img/c9ff72f9bc7e0c45cf5710d51fa48c1e.png)