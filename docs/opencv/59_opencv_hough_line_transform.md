# OpenCV - 霍夫线变换

* * *

**您可以通过使用Imgproc**类的**HoughLines()**方法应用**霍夫变换技术**来检测给定图像的形状。以下是该方法的语法。

 ****```
HoughLines(image, lines, rho, theta, threshold)

```

该方法接受以下参数 -

*   **image -** **Mat**类的对象，表示源（输入）图像。

*   **lines -** **Mat**类的对象，存储存储线参数 (r, Φ) 的向量。

*   **rho** - double 类型的变量，表示参数 r 的分辨率（以像素为单位）。

*   **theta** - double 类型的变量，表示参数 Φ 的分辨率（以弧度为单位）。

*   **Threshold** - 整数类型的变量，表示“检测”一条线的最小交叉点数量。

## 例子

以下程序演示了如何检测给定图像中的霍夫线。

```
import org.opencv.core.Core;
import org.opencv.core.Mat;
import org.opencv.core.Point;
import org.opencv.core.Scalar;

import org.opencv.imgcodecs.Imgcodecs;
import org.opencv.imgproc.Imgproc;

public class HoughlinesTest {
   public static void main(String args[]) throws Exception {
      // Loading the OpenCV core library
      System.loadLibrary( Core.NATIVE_LIBRARY_NAME );

      // Reading the Image from the file and storing it in to a Matrix object
      String file = "E:/OpenCV/chap21/hough_input.jpg";

      // Reading the image
      Mat src = Imgcodecs.imread(file,0);

      // Detecting edges of it
      Mat canny = new Mat();
      Imgproc.Canny(src, canny, 50, 200, 3, false);

      // Changing the color of the canny
      Mat cannyColor = new Mat();
      Imgproc.cvtColor(canny, cannyColor, Imgproc.COLOR_GRAY2BGR);

      // Detecting the hough lines from (canny)
      Mat lines = new Mat();
      Imgproc.HoughLines(canny, lines, 1, Math.PI/180, 100);

      System.out.println(lines.rows());
      System.out.println(lines.cols());

      // Drawing lines on the image
      double[] data;
      double rho, theta;
      Point pt1 = new Point();
      Point pt2 = new Point();
      double a, b;
      double x0, y0;

      for (int i = 0; i < lines.cols(); i++) {
         data = lines.get(0, i);
         rho = data[0];
         theta = data[1];

         a = Math.cos(theta);
         b = Math.sin(theta);
         x0 = a*rho;
         y0 = b*rho;

         pt1.x = Math.round(x0 + 1000*(-b));
         pt1.y = Math.round(y0 + 1000*(a));
         pt2.x = Math.round(x0 - 1000*(-b));
         pt2.y = Math.round(y0 - 1000 *(a));
         Imgproc.line(cannyColor, pt1, pt2, new Scalar(0, 0, 255), 6);
      }
      // Writing the image
      Imgcodecs.imwrite("E:/OpenCV/chap21/hough_output.jpg", cannyColor);

      System.out.println("Image Processed");
   }
}

```

假设以下是上述程序中指定的输入图像**hough_input.jpg 。**

![霍夫输入](img/21551f9205fe31fd19a7c551ae9e7ef4.png)

## 输出

执行程序时，您将得到以下输出 -

```
143 
1 
Image Processed

```

如果打开指定的路径，您可以观察输出图像，如下所示 -

![霍夫输出](img/69c21201670290f826fda94103142e02.png)****