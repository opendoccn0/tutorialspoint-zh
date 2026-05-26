# OpenCV - 颜色图

在 OpenCV 中，您可以使用`Imgproc`类的`applyColorMap()`方法将不同的颜色映射应用于图像。以下是该方法的语法：

`applyColorMap(Mat src, Mat dst, int colormap)`

它接受三个参数：

*   `src` - `Mat`类的对象，表示源（输入）图像。
*   `dst` - `Mat`类的对象，表示目标（输出）图像。
*   `colormap` - 整数类型的变量，表示要应用的颜色图的类型。

## 例子

以下程序演示了如何将颜色图应用到图像。

```java
import org.opencv.core.Core;
import org.opencv.core.Mat;

import org.opencv.imgcodecs.Imgcodecs;
import org.opencv.imgproc.Imgproc;

public class ColorMapTest {
   public static void main(String args[]) {
      // Loading the OpenCV core library
      System.loadLibrary(Core.NATIVE_LIBRARY_NAME);

      // Reading the Image from the file and storing it in to a Matrix object
      String file = "E:/OpenCV/chap25/color_input.jpg";
      Mat src = Imgcodecs.imread(file);

      // Creating an empty matrix to store the result
      Mat dst = new Mat();

      // Applying color map to an image
      Imgproc.applyColorMap(src, dst, Imgproc.COLORMAP_HOT);

      // Writing the image
      Imgcodecs.imwrite("E:/OpenCV/chap25/colormap_hot.jpg", dst);
      System.out.println("Image processed");
   }
}
```

假设以下是上述程序中指定的输入图像`color_input.jpg`。

![颜色输入](img/d3877f58c1b03400abd74bd9ac8260e5.png)

## 输出

执行上述程序时，您将得到以下输出：

```
Image Processed
```

如果打开指定的路径，您可以观察输出图像，如下所示：

![颜色输出](img/af5239344d93eb5c2448d61a21255019.png)

## 更多操作

除了前面示例中演示的`COLORMAP_HOT`之外，OpenCV 还提供各种其他类型的颜色图。所有这些类型都由`Imgproc`类的预定义静态字段（固定值）表示。

您可以通过将其各自的预定义值传递给`applyColorMap()`方法的名为`colormap`的参数来选择所需的颜色图类型。

```java
Imgproc.applyColorMap(src, dst, Imgproc.COLORMAP_HOT);
```

以下是代表各种类型的颜色图及其各自输出的值。

| 操作及说明 | 输出 |
| :--- | :--- |
| `COLORMAP_AUTUMN` | ![色彩图_秋季](img/87d9d5627f40a0d2af5dca9326ec6e55.png) |
| `COLORMAP_BONE` | ![颜色图_BONE](img/30c9ba39e02505e873a3e887a2694ebe.png) |
| `COLORMAP_COOL` | ![颜色映射_COOL](img/219e221fd7ca4ed062f03ed8673df6ea.png) |
| `COLORMAP_HOT` | ![颜色图_HOT](img/f621e91d1ca1ad512af4ee10cc9151d3.png) |
| `COLORMAP_HSV` | ![颜色映射_HSV](img/8af8da316d4aa77c5556bcb83d480e32.png) |
| `COLORMAP_JET` | ![颜色映射_JET](img/108cce9de7085c2ecafe0cc0f47bde28.png) |
| `COLORMAP_OCEAN` | ![颜色映射_海洋](img/a62b62a077dec51eaed11f3e1a07d80e.png) |
| `COLORMAP_PARULA` | ![颜色图_PARULA](img/3d0f6d225b8c379c8a7bcf7425f78a48.png) |
| `COLORMAP_PINK` | ![颜色映射_粉色](img/c951a6089aff9d6eba754f109d54772a.png) |
| `COLORMAP_RAINBOW` | ![颜色图_彩虹](img/0a0f0dbd5a4ac9e8156986a813938efc.png) |
| `COLORMAP_SPRING` | ![颜色映射_SPRING](img/040d0bd4f3092f7d6db9f1715ed530c7.png) |
| `COLORMAP_SUMMER` | ![色彩图_夏季](img/aae1a059c8ceb5dffd7b1ecffaaac4ef.png) |
| `COLORMAP_WINTER` | ![色彩映射_冬季](img/9c6def9c57a16209829731acac9aa558.png) |