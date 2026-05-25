# OpenCV - 添加边框

* * *

本章教您如何为蟾蜍添加图像边框。

## copyMakeBorder() 方法

您可以使用Core 类的**copyMakeBorder()**方法为图像添加各种边框，该类属于**org.opencv.core 包。**以下是该方法的语法。

```
copyMakeBorder(src, dst, top, bottom, left, right, borderType)

```

该方法接受以下参数 -

*   **src -** **Mat**类的对象，表示源（输入）图像。

*   **dst -** **Mat**类的对象，表示目标（输出）图像。

*   **top** - 整数变量，整数类型表示图像顶部边框的长度。

*   **Bottom** - 整数变量，整数类型表示图像底部边框的长度。

*   **left** - 整数变量，整数类型表示图像左侧边框的长度。

*   **right** - 整数变量，整数类型表示图像右侧边框的长度。

*   **borderType** - 整数类型的变量，表示要使用的边框的类型。

### 例子

以下程序是演示如何向给定图像添加边框的示例。

```
import org.opencv.core.Core;
import org.opencv.core.Mat;
import org.opencv.imgcodecs.Imgcodecs;

public class AddingBorder {
   public static void main( String[] args ) {
      // Loading the OpenCV core library
      System.loadLibrary( Core.NATIVE_LIBRARY_NAME );

      // Reading the Image from the file and storing it in to a Matrix object
      String file ="E:/OpenCV/chap15/input.jpg";
      Mat src = Imgcodecs.imread(file);

      // Creating an empty matrix to store the result
      Mat dst = new Mat();

      Core.copyMakeBorder(src, dst, 20, 20, 20, 20, Core.BORDER_CONSTANT);
      Imgcodecs.imwrite("E:/OpenCV/chap15/border_constant.jpg", dst);

      System.out.println("Image Processed");
   }
}

```

假设以下是上述程序中指定的输入图像**thresh_input.jpg 。**

![阈值输入](img/c5b81c9a0b9222705096c794d002c22b.png)

### 输出

执行程序时，您将得到以下输出 -

```
Image Processed

```

如果打开指定的路径，您可以观察输出图像，如下所示 -

![添加边框输出](img/9fb87ccb945f462a3bc76dd716b55797.png)

## 其他类型的边框

除了前面示例中演示的边框类型**BORDER_CONSTANT之外，OpenCV 还满足各种其他类型的边框。**所有这些类型都由 Core 类的预定义静态字段（固定值）表示。

**您可以通过将其各自的预定义值传递给copyMakeBorder()**方法的名为**borderType**的参数来选择所需的阈值操作的类型。

 **```
Core.copyMakeBorder(src, dst, 20, 20, 20, 20, Core.BORDER_CONSTANT);

```

以下是代表各种类型的边界操作及其各自输出的值。

| 操作及说明 | 输出 |
| **BORDER_CONSTANT** | ![BORDER_CONSTANT](img/e7f1e244b82318cec6ab1e8ddd473593.png) |
| **BORDER_ISOLATED** | ![BORDER_ISOLATED](img/3614b6593bedba196ac9fece3c92ef6d.png) |
| **BORDER_DEFAULT** | ![BORDER_DEFAULT](img/a2bf02817cac3e75ca372a694a5c0f29.png) |
| **BORDER_REFLECT** | ![BORDER_REFLECT](img/a10992d80972c67c24043eaec57f07c7.png) |
| **BORDER_REFLECT_101** | ![BORDER_REFLECT_101](img/97af64e516ca22b983f7fb8516fca71a.png) |
| **BORDER_REFLECT101** | ![BORDER_REFLECT101](img/991a4018c8dd2e044e4a01881815d45c.png) |
| **BORDER_REPLICATE** | ![BORDER_REPLICATE](img/1c6226c1602a3b2ff207815a4706c7d3.png) |
| **BORDER_WRAP** | ![BORDER_WRAP](img/2737883df41c1dccd390903c26591b1f.png) |**