# Java DIP - 应用盒式过滤器

我们应用 Box 滤镜来模糊图像。盒式过滤器的尺寸可以是 3x3、5x5、9x9 等。

我们使用`OpenCV`函数`filter2D`将 Box 滤波器应用于图像。它可以在`Imgproc`包下找到。其语法如下：

```
filter2D(src, dst, depth , kernel, anchor, delta, BORDER_DEFAULT );
```

函数参数描述如下：

| 序号 | 参数和描述 |
| :--- | :--- |
| 1 | `src`：这是源图像。 |
| 2 | `dst`：这是目的地图像。 |
| 3 | `depth`：它是`dst`的深度。负值（例如-1）表示深度与源相同。 |
| 4 | `kernel`：就是通过图像来扫描的内核。 |
| 5 | `anchor`：它是锚点相对于其内核的位置。位置点（-1，-1）默认表示中心。 |
| 6 | `delta`：它是在卷积过程中添加到每个像素的值。默认为 0。 |
| 7 | `BORDER_DEFAULT`：我们默认这个值。 |

除了`filter2D()`方法之外，`Imgproc`类还提供了其他方法。它们被简要描述：

| 序号 | 方法及说明 |
| :--- | :--- |
| 1 | `cvtColor(Mat src, Mat dst, int code, int dstCn)`：它将图像从一种颜色空间转换为另一种颜色空间。 |
| 2 | `dilate(Mat src, Mat dst, Mat kernel)`：它通过使用特定的结构元素来扩大图像。 |
| 3 | `equalizeHist(Mat src, Mat dst)`：它均衡灰度图像的直方图。 |
| 4 | `filter2D(Mat src, Mat dst, int depth, Mat kernel, Point anchor, double delta)`：它将图像与内核进行卷积。 |
| 5 | `GaussianBlur(Mat src, Mat dst, Size ksize, double sigmaX)`：它使用高斯滤波器模糊图像。 |
| 6 | `integral(Mat src, Mat sum)`：它计算图像的积分。 |

## 例子

以下示例演示了如何使用`Imgproc`类将 Box 滤镜应用于灰度图像。

```
import org.opencv.core.Core;
import org.opencv.core.CvType;
import org.opencv.core.Mat;

import org.opencv.highgui.Highgui;
import org.opencv.imgproc.Imgproc;

public class convolution {
   public static void main( String[] args ) {

      try {
         int kernelSize = 9;
         System.loadLibrary( Core.NATIVE_LIBRARY_NAME );

         Mat source = Highgui.imread("grayscale.jpg",  Highgui.CV_LOAD_IMAGE_GRAYSCALE);
         Mat destination = new Mat(source.rows(),source.cols(),source.type());
         Mat kernel = Mat.ones(kernelSize,kernelSize, CvType.CV_32F);	      

         for(int i=0; i<kernel.rows(); i++) {
            for(int j=0; j<kernel.cols(); j++) {

               double[] m = kernel.get(i, j);

               for(int k =0; k<m.length; k++) {
                  m[k] = m[k]/(kernelSize * kernelSize);
               }
               kernel.put(i,j, m);
            }
         }	   

         Imgproc.filter2D(source, destination, -1, kernel);
         Highgui.imwrite("output.jpg", destination);

      } catch (Exception e) {
         System.out.println("Error: " + e.getMessage());
      }
   }
}
```

## 输出

当您执行给定的代码时，会看到以下输出：

### 原始图像

![应用盒式过滤器教程](img/cd3686863fd84192fdf54714895590d1.png)

在此示例中，我们将图像与以下过滤器（内核）进行卷积。随着图像尺寸的增加，该滤镜会导致图像变得模糊。

该原始图像已与大小为 5 的盒式滤波器进行了卷积，如下所示：

### 尺寸 5 的箱式过滤器

| 1/25 | 1/25 | 1/25 | 1/25 | 1/25 |
| :--- | :--- | :--- | :--- | :--- |
| 1/25 | 1/25 | 1/25 | 1/25 | 1/25 |
| 1/25 | 1/25 | 1/25 | 1/25 | 1/25 |
| 1/25 | 1/25 | 1/25 | 1/25 | 1/25 |
| 1/25 | 1/25 | 1/25 | 1/25 | 1/25 |

### 卷积图像（带尺寸为 5 的盒式滤波器）

![应用盒式过滤器教程](img/2441ac51901822c361cc011f94eb27f4.png)

### 卷积图像（带尺寸为 9 的盒式滤波器）

![应用盒式过滤器教程](img/9b0abc27daf17facd97706b3dc9be641.png)