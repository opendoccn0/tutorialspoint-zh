# Java DIP - 腐蚀和膨胀

在本章中，我们学习应用两种非常常见的形态学运算符：扩张和侵蚀。

我们使用`OpenCV`函数`erode`和`dilate`。它们可以在`Imgproc`包下找到。其语法如下 -

```
Imgproc.erode(source, destination, element);
Imgproc.dilate(source, destination, element);
```

参数描述如下 -

| 序号 | 参数及说明 |
| :--- | :--- |
| 1 | `source` 这是源图像。 |
| 2 | `destination` 这是目的地图像。 |
| 3 | `element` 它是用于腐蚀和膨胀的结构元素，如果`element=Mat()`，则使用3 x 3矩形结构元素。 |

除了 `erode()` 和 `dilate()` 方法之外，`Imgproc` 类还提供其他方法。它们被简要描述 -

| 序号 | 方法及说明 |
| :--- | :--- |
| 1 | `cvtColor(Mat src, Mat dst, int code, int dstCn)` 它将图像从一种颜色空间转换为另一种颜色空间。 |
| 2 | `dilate(Mat src, Mat dst, Mat kernel)` 它通过使用特定的结构元素来扩大图像。 |
| 3 | `equalizeHist(Mat src, Mat dst)` 它均衡灰度图像的直方图。 |
| 4 | `filter2D(Mat src, Mat dst, int depth, Mat kernel, Point anchor, double delta)` 它将图像与内核进行卷积。 |
| 5 | `GaussianBlur(Mat src, Mat dst, Size ksize, double sigmaX)` 它使用高斯滤波器模糊图像。 |
| 6 | `integral(Mat src, Mat sum)` 它计算图像的积分。 |

## 例子

以下示例演示了如何使用 `Imgproc` 类对图像执行腐蚀和膨胀 -

```
import org.opencv.core.Core;
import org.opencv.core.CvType;
import org.opencv.core.Mat;
import org.opencv.highgui.Highgui;
import org.opencv.imgproc.Imgproc;

public class main {
   public static void main( String[] args ) {

      try{
         System.loadLibrary( Core.NATIVE_LIBRARY_NAME );
         Mat source = Highgui.imread("digital_image_processing.jpg",  Highgui.CV_LOAD_IMAGE_COLOR);
         Mat destination = new Mat(source.rows(),source.cols(),source.type());

         destination = source;

         int erosion_size = 5;
         int dilation_size = 5;

         Mat element = Imgproc.getStructuringElement(Imgproc.MORPH_RECT, new  Size(2*erosion_size + 1, 2*erosion_size+1));
         Imgproc.erode(source, destination, element);
         Highgui.imwrite("erosion.jpg", destination);

         source = Highgui.imread("digital_image_processing.jpg",  Highgui.CV_LOAD_IMAGE_COLOR);

         destination = source;

         Mat element1 = Imgproc.getStructuringElement(Imgproc.MORPH_RECT, new  Size(2*dilation_size + 1, 2*dilation_size+1));
         Imgproc.dilate(source, destination, element1);
         Highgui.imwrite("dilation.jpg", destination);

      } catch (Exception e) {
         System.out.println("error:" + e.getMessage());
      }
   }
}
```

## 输出

当您执行给定的代码时，会看到以下输出 -

### 原始图像

![腐蚀和膨胀教程](img/97315114c68e7adc8d078bf633e6c98f.png)

在上面的原始图像上，执行了一些腐蚀和膨胀操作，如下面的输出所示 -

### 侵蚀

![腐蚀和膨胀教程](img/311ad857282a9da46c21b4624f40605a.png)

### 扩张

![腐蚀和膨胀教程](img/7cf9c2b518ed4b331c3379aa5e4abd13.png)