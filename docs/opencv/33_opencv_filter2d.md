# OpenCV - Filter2D

* * *

Filter2D 操作将图像与内核进行卷积。**您可以使用imgproc类的****Filter2D()**方法对图像执行此操作。以下是该方法的语法 -

 **```
filter2D(src, dst, ddepth, kernel)

```

该方法接受以下参数 -

*   **src** -表示此操作的源（输入图像）的**Mat对象。**

*   **dst** -表示此操作的目标（输出图像）的**Mat对象。**

*   **ddepth** - 表示输出图像深度的整数类型变量。

*   **kernel** -表示卷积核的**Mat对象。**

## 例子

以下程序演示了如何对图像执行 Filter2D 操作。

```
import org.opencv.core.Core;
import org.opencv.core.CvType;
import org.opencv.core.Mat;
import org.opencv.imgcodecs.Imgcodecs;
import org.opencv.imgproc.Imgproc;

public class Filter2D {
   public static void main( String[] args ) {
      //Loading the OpenCV core library  
      System.loadLibrary( Core.NATIVE_LIBRARY_NAME );

      //Reading the Image from the file and storing it in to a Matrix object
      String file ="E:/OpenCV/chap11/filter_input.jpg";
      Mat src = Imgcodecs.imread(file);

      //Creating an empty matrix to store the result
      Mat dst = new Mat();

      // Creating kernel matrix
      Mat kernel = Mat.ones(2,2, CvType.CV_32F);

      for(int i = 0; i<kernel.rows(); i++) {
         for(int j = 0; j<kernel.cols(); j++) {
            double[] m = kernel.get(i, j);

            for(int k = 1; k<m.length; k++) {
               m[k] = m[k]/(2 * 2);
            }
            kernel.put(i,j, m);
         }
      }
      Imgproc.filter2D(src, dst, -1, kernel);
      Imgcodecs.imwrite("E:/OpenCV/chap11/filter2d.jpg", dst);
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

![二维滤波器](img/cb2f57e8c0fbab8bb978e182e23d6a63.png)**