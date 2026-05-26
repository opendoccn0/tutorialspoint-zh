# PHP ImageMagick - 修改颜色

在本章中，您将学习使用 Imagemagick 提供的一些内置函数来修改和替换图像中的不同颜色。

使用Imagemagick，您可以调整亮度、对比度、色调、饱和度和其他颜色参数。您甚至可以创建复杂的效果，例如合并多个图层或向照片添加特殊滤镜。本教程将概述 PHP Imagemagick 的工作原理以及如何使用它快速轻松地修改数字图像中的颜色。

## 为图像着色

Imagemagick 的 `colorizeImage()` 函数是更改图像任何部分颜色的有效方法。此功能的工作原理是将所选的填充颜色与图片中的每个像素混合，创建颜色之间的无缝过渡并产生专业外观的结果。

*   该过程消除了与改变图像颜色相关的大部分体力劳动，例如选择特定区域或手绘部分。
*   此外，它还可以节省时间，因为它允许用户快速轻松地进行这些更改，而不会牺牲质量。

### 句法

```
public Imagick::colorizeImage(mixed $colorize, mixed $opacity, bool $legacy = false): bool
```

该函数有 2 个参数 - `colorize` 和 `opacity`。

*   `colorize` 是一个 `Imagick` 对象或包含 colorize 颜色的字符串，
*   `opacity` 是一个 `Imagick` 对象或包含不透明度值的浮点值。

如果不透明度为 1.0，则完全不透明，0.0 表示完全透明。

### 例子

在这个例子中，您将能够清楚地理解 `colorizeImage()` 的用法。首先创建一个 `imagick` 对象并获取输入图像。然后，应用 `colorizeImage()` 函数并获取所需的参数（`colorize=red` 和 `opacity=1`）。混合颜色后的图像使用 `writeImage()` 函数显示输出。

```
<?php
   $image = new Imagick($_SERVER['DOCUMENT_ROOT'] . "/test/image.png");
   $image->colorizeImage('red', 1, true);
   $image->writeImage($_SERVER['DOCUMENT_ROOT'] . "/test/colorizeImage.png");
?>
```

假设以下是程序中的输入图像（`image.png`） -

![为图像着色](img/f4dce059f0f91b318175f6b085d1c9db.png)

### 输出

![为图像着色](img/3f941cb170778bd66c58858bdc2c3778.png)

## 创建蓝移图像

当需要在月光下或夜间表示图像时，您可以使用 `blueShiftImage()` 方法来实现。该方法以图像为参数，对图像的颜色进行静音，以模拟月光下的夜间场景并产生输出图像。

*   它还可能涉及调整亮度级别、饱和度、对比度和其他功能，以确保最终结果尽可能接近在自然光条件下观看这些图像时的预期结果。
*   此外，该技术还可用于创意目的；通过操纵颜色值，可以在黄昏时分甚至在人工照明的室内拍摄照片来实现有趣的效果。

### 句法

```
public Imagick::blueShiftImage(float $factor = 1.5): bool
```

该函数采用一个因子值作为其参数。它指定使图像颜色静音的值。

### 例子

此示例显示 `blueShiftImage()` 函数的实现。创建一个新的 `imagick` 对象并将图像作为输入。现在，应用 `blueShiftImage()` 函数，并以因子作为参数，获得的输出图像的形式为 `blueShiftImage.png`。

```
<?php
   $image = new Imagick($_SERVER['DOCUMENT_ROOT'] . "/test/image.png");
   $image->blueShiftImage(2);
   $image->writeImage($_SERVER['DOCUMENT_ROOT'] . "/test/blueShiftImage.png");
?>
```

假设以下是程序中的输入图像（`image.png`） -

![创建蓝移图像](img/fd9cad4185b4b07e7baceed0455e0033.png)

### 输出

![创建蓝移图像](img/773538fa5441d47e8af76b4dfd6fdb21.png)

## 替换图像中的颜色

在本节中，您将学习替换图像中的颜色。Imagemagick 中有一个名为 `clutImage()` 的内置函数来执行此任务。借助此功能，图像中的所有颜色都将替换为用户需要的特定颜色。该函数将图像作为输入，并在替换颜色后生成图像作为输出。

`clutImage()` 函数用途广泛，可用于实现各种不同的效果。例如，您可以使用它通过用一种颜色替换原始图像中的所有颜色来创建单色图像。

您还可以使用它通过将较暗的色调替换为较亮的色调来为现有照片添加活力和对比度。

### 句法

```
public Imagick::clutImage(Imagick $lookup_table, int $channel = Imagick::CHANNEL_DEFAULT): bool
```

该函数接受 2 个参数。

*   `lookup_table` 这是一个包含颜色查找表的 `Imagick` 对象
*   `channel` 是 `ChannelType` 常量。

### 例子

在以下示例中，创建了一个 `Imagick` 对象，并使用图像作为其输入。然后创建第二个 `Imagick` 对象并生成一个新图像，该图像从查找表中选择“紫色”。`clutImage()` 方法用于替换颜色，其中指定了 'violet' 并且未声明 `ChannelType` 常量；因此，将使用默认通道。

```
<?php
   $image = new Imagick($_SERVER['DOCUMENT_ROOT'] . "/test/imagee.png");
   $clut = new Imagick();
   $clut->newImage(1, 1, new ImagickPixel('violet'));
   $image->clutImage($clut);
   $image->writeImage($_SERVER['DOCUMENT_ROOT'] . "/test/clutImage.png");
?>
```

假设以下是程序中的输入图像（`image.png`） -

![替换颜色图像](img/25a50b47418ee889a2aa2dff38f9dea5.png)

### 输出

![替换颜色图像](img/7226f141a9c9e21606a813bc2ebcda84.png)

## 图像的否定

否定图像中的颜色意味着颜色的反转或反转。例如，假设图像包含白色和黑色。取消颜色后，白色变为黑色，黑色变为白色。

`negateImage()` 函数用于否定/反转 PHP ImageMagick 中的颜色，

您还可以使用此效果通过将浅色调更改为深色或将深色调更改为明亮色调来创建高对比度图像。此外，通过应用部分色彩否定，可以在图像中实现更微妙的色彩变化；这意味着只有图像的某些部分受到影响，而其他部分则保持不变。

### 句法

```
public Imagick::negateImage(bool $gray, int $channel = Imagick::CHANNEL_DEFAULT): bool
```

该函数接受 2 个参数：`gray` 和 `channel`。

*   `gray` 是一个布尔值，决定是否取消图像中的灰度像素。
*   `channel` 提供对您的通道模式有效的任何通道常量。

要应用多个通道，必须使用按位运算符组合 `ChannelType` 常量。

### 例子

在下面的例子中，您可以清楚地了解 `negateImage()` 函数的实现。首先，创建一个新的 `imagick` 对象并输入图像。然后在图像上应用 `negateImage()` 函数，并在 `writeImage()` 函数的帮助下显示输出图像。

```
<?php
   $image = new Imagick($_SERVER['DOCUMENT_ROOT'] . "/test/image.png");
   $image->negateImage('true');
   $image->writeImage($_SERVER['DOCUMENT_ROOT'] . "/test/negateImage.png");
?>
```

假设以下是程序中的输入图像（`image.png`） -

![否定图像](img/5531f6f685f6265f990593c1e67d0da1.png)

### 输出

![否定图像](img/60ef0c8687838dcd6e0534fb8e3766a2.png)