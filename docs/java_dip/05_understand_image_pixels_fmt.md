# Java DIP - 图像像素

图像包含二维像素阵列。它实际上是构成图像的那些像素的值。通常图像可以是彩色或灰度的。

在Java中，`BufferedImage`类用于处理图像。您需要调用`BufferedImage`类的`getRGB()`方法来获取像素的值。

## 获取像素值

可以使用以下语法接收像素值 -
```java
Color c = new Color(image.getRGB(j, i));
```

## 获取 RGB 值

`getRGB()`方法将行索引和列索引作为参数并返回适当的像素。对于彩色图像，它返回三个值（红、绿、蓝）。它们可以得到如下 -
```java
c.getRed();
c.getGreen();
c.getBlue();
```

## 获取图像的宽度和高度

图像的高度和宽度可以通过调用`BufferedImage`类的`getWidth()`和`getHeight()`方法来获取。它的语法如下：
```java
int width = image.getWidth();
int height = image.getHeight();
```

除了这些方法之外，`BufferedImage`类还支持其他方法。它们被简要描述：

| 序号 | 方法及说明 |
| :--- | :--- |
| 1 | `copyData(WritableRaster outRaster)` 它计算`BufferedImage`的任意矩形区域并将其复制到指定的`WritableRaster`中。 |
| 2 | `getColorModel()` 它返回图像的`ColorModel`。 |
| 3 | `getData()` 它将图像作为一个大图块返回。 |
| 4 | `getData(Rectangle rect)` 它计算并返回`BufferedImage`的任意区域。 |
| 5 | `getGraphics()` 此方法返回`Graphics2D`，但此处是为了向后兼容。 |
| 6 | `getHeight()` 它返回`BufferedImage`的高度。 |
| 7 | `getMinX()` 它返回此`BufferedImage`的最小x坐标。 |
| 8 | `getMinY()` 它返回此`BufferedImage`的最小y坐标。 |
| 9 | `getRGB(int x, int y)` 它返回默认RGB颜色模型(`TYPE_INT_ARGB`)和默认sRGB颜色空间中的整数像素。 |
| 10 | `getType()` 它返回图像类型。 |

### 例子

以下示例演示了使用Java `BufferedImage`类显示大小为(100 x 100)的图像的像素 -
```java
import java.awt.*;
import java.awt.image.BufferedImage;
import java.io.*;
import javax.imageio.ImageIO;
import javax.swing.JFrame;

class Pixel {
   BufferedImage image;
   int width;
   int height;

   public Pixel() {
      try {
         File input = new File("blackandwhite.jpg");
         image = ImageIO.read(input);
         width = image.getWidth();
         height = image.getHeight();

         int count = 0;

         for(int i=0; i<height; i++) {

            for(int j=0; j<width; j++) {

               count++;
               Color c = new Color(image.getRGB(j, i));
               System.out.println("S.No: " + count + " Red: " + c.getRed() +"  Green: " + c.getGreen() + " Blue: " + c.getBlue());
            }
         }

      } catch (Exception e) {}
   }

   static public void main(String args[]) throws Exception {
      Pixel obj = new Pixel();
   }
}
```

### 输出

当您执行上面的示例时，它将打印以下图像的像素 -

**原始图像**

![了解图像像素教程](img/ec4d61b55fedbf9162c5147374fec2d1.png)

**像素输出**

![了解图像像素教程](img/dcd89f6f5120ebe8f3cc2353b93a224c.png)

如果向下滚动输出，则会看到以下模式 -

![了解图像像素教程](img/94bcd369de1b113cc3827a2cff3d0fc9.png)