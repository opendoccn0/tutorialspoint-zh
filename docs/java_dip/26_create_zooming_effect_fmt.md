# Java DIP - 创建缩放效果

缩放是放大图像以使图像中的细节变得更加明显和突出的过程。

我们使用`OpenCV`函数`resize`对图像进行缩放。它可以在`Imgproc`包下找到。其语法如下：

```java
Imgproc.resize(source, destination, destination.size(), zoomFactor, zoomFactor, Interpolation);
```

在调整大小函数中，我们传递源图像、目标图像及其大小、缩放系数以及要使用的插值方法。

可用的插值方法如下所述：

| 序号 | 插值方法及说明 |
| :--- | :--- |
| 1 | `INTER_NEAREST` 它是最近邻插值。 |
| 2 | `INTER_LINEAR` 它是双线性插值（默认使用）。 |
| 3 | `INTER_AREA` 它使用像素面积关系进行重采样。它可能是图像抽取的首选方法，因为它提供了更自由的结果。 |
| 4 | `INTER_CUBIC` 它是 4x4 像素邻域的双三次插值。 |
| 5 | `INTER_LANCZOS4` 它是 8x8 像素邻域的 Lanczos 插值。 |

除了调整大小方法之外，`Imgproc`类还提供了其他方法。它们被简要描述：

| 序号 | 方法及说明 |
| :--- | :--- |
| 1 | `cvtColor(Mat src, Mat dst, int code, int dstCn)` 它将图像从一种颜色空间转换为另一种颜色空间。 |
| 2 | `dilate(Mat src, Mat dst, Mat kernel)` 它通过使用特定的结构元素来扩大图像。 |
| 3 | `equalizeHist(Mat src, Mat dst)` 它均衡灰度图像的直方图。 |
| 4 | `filter2D(Mat src, Mat dst, int ddepth, Mat kernel, Point anchor, double delta)` 它将图像与内核进行卷积。 |
| 5 | `GaussianBlur(Mat src, Mat dst, Size ksize, double sigmaX)` 它使用高斯滤波器模糊图像。 |
| 6 | `integral(Mat src, Mat sum)` 它计算图像的积分。 |

## 例子

以下示例演示了如何使用`Imgproc`类对图像应用缩放。

```java
import org.opencv.core.Core;
import org.opencv.core.Mat;
import org.opencv.highgui.Highgui;
import org.opencv.imgproc.Imgproc;

public class Main {
   public static void main( String[] args ) {
      try {
         int zoomingFactor = 2;
         System.loadLibrary( Core.NATIVE_LIBRARY_NAME );

         Mat source = Highgui.imread("image.jpg", Highgui.CV_LOAD_IMAGE_GRAYSCALE);
         Mat destination = new Mat(source.rows() * zoomingFactor, source.cols() * zoomingFactor, source.type());

         Imgproc.resize(source, destination, destination.size(), zoomingFactor, zoomingFactor, Imgproc.INTER_NEAREST);
         Highgui.imwrite("zoomed.jpg", destination);
      } catch (Exception e) {
         System.out.println("Error: "+e.getMessage());
      }
   }
}
```

## 输出

当您执行给定的代码时，会看到以下输出：

### 原始图像

![创建缩放效果教程](img/cd3686863fd84192fdf54714895590d1.png)

### 缩放图像（缩放系数−2）

![创建缩放效果教程](img/411cfb75449745f6636a1579b8622b2a.png)