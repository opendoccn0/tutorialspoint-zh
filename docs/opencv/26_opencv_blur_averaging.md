# OpenCV - 模糊（平均）

* * *

模糊（平滑）是用于减少图像噪声的常用图像处理操作。该过程会从图像中删除高频内容（例如边缘）并使其变得平滑。

一般来说，模糊是通过低通滤波器内核对图像进行卷积（图像的每个元素都添加到其局部邻居，由内核加权）来实现的。

## 模糊（平均）

在此操作期间，图像与盒式滤波器（标准化）进行卷积。在此过程中，图像的中心元素被内核区域中所有像素的平均值所取代。

**您可以使用imgproc**类的**Blur()**方法对图像执行此操作。以下是该方法的语法 -

 **```
blur(src, dst, ksize, anchor, borderType)

```

该方法接受以下参数 -

*   **src** -表示此操作的源（输入图像）的**Mat对象。**

*   **dst** -表示此操作的目标（输出图像）的**Mat对象。**

*   **ksize** -表示内核大小的**Size对象。**

*   **锚**- 表示锚点的整数类型的变量。

*   **borderType** - 整数类型的变量，表示要用于输出的边框类型。

## 例子

以下程序演示了如何对图像执行平均（模糊）操作。

```
import org.opencv.core.Core;
import org.opencv.core.Mat;
import org.opencv.core.Point;
import org.opencv.core.Size;
import org.opencv.imgcodecs.Imgcodecs;
import org.opencv.imgproc.Imgproc;

public class BlurTest {
   public static void main(String args[]) {
      // Loading the OpenCV core library
      System.loadLibrary( Core.NATIVE_LIBRARY_NAME );

      // Reading the Image from the file and storing it in to a Matrix object
      String file ="C:/EXAMPLES/OpenCV/sample.jpg";
      Mat src = Imgcodecs.imread(file);

      // Creating an empty matrix to store the result
      Mat dst = new Mat();

      // Creating the Size and Point objects
      Size size = new Size(45, 45);
      Point point = new Point(20, 30);

      // Applying Blur effect on the Image
      Imgproc.blur(src, dst, size, point, Core.BORDER_DEFAULT);

      // blur(Mat src, Mat dst, Size ksize, Point anchor, int borderType)
      // Writing the image
      Imgcodecs.imwrite("E:/OpenCV/chap9/blur.jpg", dst);
      System.out.println("Image processed");
   }
}

```

假设以下是上述程序中指定的输入图像**sample.jpg 。**

![示例图片](img/d951d8cf335c21334c77be81d7b8ac34.png)

## 输出

执行程序时，您将得到以下输出 -

```
Image Processed

```

如果打开指定的路径，您可以观察输出图像，如下所示 -

![模糊（平均）](img/7eed7be4e2f50d38bdc79322a60eaf35.png)**