# OpenCV - 缩放

* * *

您可以使用**imgproc类的****resize()**方法对图像执行**缩放**。以下是该方法的语法。

 ****```
resize(Mat src, Mat dst, Size dsize, double fx, double fy, int interpolation)

```

该方法接受以下参数 -

*   **src** -表示此操作的源（输入图像）的**Mat对象。**

*   **dst** -表示此操作的目标（输出图像）的**Mat对象。**

*   **dsize** -表示输出图像大小的**Size对象。**

*   **fx** - double 类型的变量，表示沿水平轴的比例因子。

*   **fy** - double 类型的变量，表示沿垂直轴的比例因子。

*   **Interpolation** - 表示插值方法的整数变量。

## 例子

以下程序演示了如何对图像应用**比例变换。**

```
import org.opencv.core.Core;
import org.opencv.core.Mat;
import org.opencv.core.Size;

import org.opencv.imgcodecs.Imgcodecs;
import org.opencv.imgproc.Imgproc;

public class Scaling {
   public static void main(String args[]) {
      // Loading the OpenCV core library
      System.loadLibrary( Core.NATIVE_LIBRARY_NAME );

      // Reading the Image from the file and storing it in to a Matrix object
      String file ="E:/OpenCV/chap24/transform_input.jpg";
      Mat src = Imgcodecs.imread(file);

      // Creating an empty matrix to store the result
      Mat dst = new Mat();

      // Creating the Size object
      Size size = new Size(src.rows()*2, src.rows()*2);

      // Scaling the Image
      Imgproc.resize(src, dst, size, 0, 0, Imgproc.INTER_AREA);

      // Writing the image
      Imgcodecs.imwrite("E:/OpenCV/chap24/scale_output.jpg", dst);

      System.out.println("Image Processed");
   }
}

```

假设以下是上述程序中指定的输入图像**transform_input.jpg （大小-宽度：300px和高度：300px）。**

![变换输入](img/9a3c3567596b738f3951a28645627b0f.png)

## 输出

执行程序时，您将得到以下输出 -

```
Image Processed

```

如果打开指定路径，可以观察输出图像如下（大小 - 宽度：600px 和高度：600px） -

![规模输出](img/a7f4cc778f0b649658c66130c44f8b33.png)****