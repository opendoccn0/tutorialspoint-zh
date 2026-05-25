# OpenCV - 形态运算

* * *

**在前面的章节中，我们讨论了腐蚀**和**膨胀**的过程。除了这两个之外，OpenCV还有更多的形态学变换。**Imgproc**类方法的morphologyEx **()**用于对给定图像执行这些操作。

 **以下是该方法的语法 -

```
morphologyEx(src, dst, op, kernel)

```

该方法接受以下参数 -

*   **src -** **Mat**类的对象，表示源（输入）图像。

*   **dst -** **Mat**类的对象，表示目标（输出）图像。

*   **op** - 表示形态运算类型的整数。

*   **内核**- 内核矩阵。

### 例子

以下程序演示了如何使用 OpenCV 库在图像上应用形态学操作**“top-hat” 。**

```
import org.opencv.core.Core;
import org.opencv.core.CvType;
import org.opencv.core.Mat;
import org.opencv.imgcodecs.Imgcodecs;
import org.opencv.imgproc.Imgproc;

public class MorphologyExTest {
   public static void main(String args[]) {
      // Loading the OpenCV core library
      System.loadLibrary( Core.NATIVE_LIBRARY_NAME );

      // Reading the Image from the file and storing it in to a Matrix object
      String file ="E:/OpenCV/chap12/morph_input.jpg";
      Mat src = Imgcodecs.imread(file);

      // Creating an empty matrix to store the result
      Mat dst = new Mat();

      // Creating kernel matrix
      Mat kernel = Mat.ones(5,5, CvType.CV_32F);

      // Applying Blur effect on the Image 
      Imgproc.morphologyEx(src, dst, Imgproc.MORPH_TOPHAT, kernel);

      // Writing the image
      Imgcodecs.imwrite("E:/OpenCV/chap12/morph_tophat.jpg", dst);

      System.out.println("Image Processed");
   } 
}

```

假设以下是上述程序中指定的输入图像**morph_input.jpg 。**

![变形输入](img/a2061d2c589c9f8c39eb10bd50cc6cde.png)

### 输出

执行程序时，您将得到以下输出 -

```
Image Processed

```

如果打开指定的路径，您可以观察输出图像，如下所示 -

![变形输出](img/f70f736ca34a38012d37cc65fded148f.png)

## 更多操作

除了前面**示例中演示的形态学运算****TOPHAT**之外，OpenCV 还满足各种其他类型的形态学需求。**所有这些类型都由Imgproc**类的预定义静态字段（固定值）表示。

 ******您可以通过将各自的预定义值传递给morphologyEx()**方法的参数**op**来选择所需的形态类型。

 **```
// Applying Blur effect on the Image
Imgproc.morphologyEx(src, dst, Imgproc.MORPH_TOPHAT, kernel);

```

以下是表示形态学运算类型及其各自输出的值。

| 操作及说明 | 输出 |
| **MORPH_BLACKHAT** | ![MORPH_BLACKHAT](img/057a815ee4eb39234afb63216c403e87.png) |
| **MORPH_CLOSE** | ![MORPH_CLOSE](img/cf9ded8c9bd8ccc85b058f04ed2465f4.png) |
| **MORPH_CROSS** | ![MORPH_CROSS](img/9916a20f45eb1cdff270faa8237e2a35.png) |
| **MORPH_DILATE** | ![MORPH_DILATE](img/463e0d05b27ab2a2297730b975db8009.png) |
| **MORPH_椭圆** | ![MORPH_椭圆](img/bcacaa23c1c94b80e1a560084cb1ba99.png) |
| **MORPH_ERODE** | ![MORPH_ERODE](img/13b8af497277487479f8ec982d2b11f9.png) |
| **MORPH_GRADIENT** | ![MORPH_GRADIENT](img/b5f4f9945471cdfb53042ce9bac88bc5.png) |
| **MORPH_OPEN** | ![MORPH_OPEN](img/cf8096b3ebbbc8f6084eff4d97b78d12.png) |
| **MORPH_RECT** | ![MORPH_RECT](img/1cdaa15143aa7f652bb74cb61eb05da5.png) |
| **MORPH_TOPHAT** | ![MORPH_TOPHAT](img/441e5ced3f745710a455ee7e6de313cb.png) |********