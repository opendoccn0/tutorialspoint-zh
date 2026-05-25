# OpenCV - SQRBox 滤波器

* * *

**您可以使用imgproc类的****boxFilter()**方法对图像执行 SQRBox Filter 操作。以下是该方法的语法 -

 **```
sqrBoxFilter(src, dst, ddepth, ksize)

```

该方法接受以下参数 -

*   **src** -表示此操作的源（输入图像）的**Mat对象。**

*   **dst** -表示此操作的目标（输出图像）的**Mat对象。**

*   **ddepth** - 表示输出图像深度的整数类型变量。

*   **ksize** -表示模糊内核大小的**Size对象。**

## 例子

以下程序演示了如何对给定图像执行 Sqrbox 过滤操作。

```
import org.opencv.core.Core;
import org.opencv.core.Mat;
import org.opencv.core.Size;
import org.opencv.imgcodecs.Imgcodecs;
import org.opencv.imgproc.Imgproc;

public class SqrBoxFilterTest {
   public static void main( String[] args ) {
      // Loading the OpenCV core library
      System.loadLibrary( Core.NATIVE_LIBRARY_NAME );

      // Reading the Image from the file and storing it in to a Matrix object
      String file ="E:/OpenCV/chap11/filter_input.jpg";
      Mat src = Imgcodecs.imread(file);

      // Creating an empty matrix to store the result
      Mat dst = new Mat();

      // Applying Box Filter effect on the Image
      Imgproc.sqrBoxFilter(src, dst, -1, new Size(1, 1));

      // Writing the image
      Imgcodecs.imwrite("E:/OpenCV/chap11/sqrboxfilter.jpg", dst);

      System.out.println("Image Processed");
   } 
}

```

假设以下是上述程序中指定的输入图像**filter_input.jpg 。**

![过滤器输入](img/69221d58408461751f417544176143c8.png)

## 输出

执行程序时，您将得到以下输出 -

```
Image Processed

```

如果打开指定的路径，您可以观察输出图像，如下所示 -

![SQR盒式过滤器](img/fbcea7c39f0fa00c76a646f7d017557f.png)**