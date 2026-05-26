# Pygame - 转换图像

`pygame.transform` 模块包含许多函数的定义，用于操作从图像或文本块获取的 `Surface` 对象。表面的操作包括翻转、旋转、缩放、调整大小和缩放对象。

在 `pygame.transform` 模块中可以找到以下函数。

| 函数 | 描述 |
| --- | --- |
| `flip()` | 垂直和水平翻转 |
| `scale()` | 调整大小到新分辨率 |
| `rotate()` | 旋转图像 |
| `rotozoom()` | 过滤缩放和旋转 |
| `scale2x()` | 专门的图像倍增器 |
| `smoothscale()` | 平滑地将表面缩放到任意尺寸 |
| `get_smoothscale_backend()` | 返回正在使用的 smoothscale 滤波器版本 - 'GENERIC'、'MMX' 或 'SSE' |
| `set_smoothscale_backend()` | 将 smoothscale 滤波器版本设置为“GENERIC”、“MMX”或“SSE”之一 |
| `chop()` | 获取已删除内部区域的图像的副本 |
| `laplacian()` | 查找曲面中的边缘 |
| `average_surfaces()` | 从多个曲面中找出平均曲面。 |
| `average_color()` | 求表面的平均颜色 |
| `threshold()` | 查找表面中的哪些像素以及有多少像素在“search_color”或“search_surf”的阈值内。 |

## flip() 函数

让我们首先使用 `flip()` 函数，其语法如下：

```python
flip(Surface, xbool, ybool)
```

此功能可以水平、垂直或两者都翻转表面对象。方向由两个布尔参数决定。

要水平翻转图像，请使用以下命令：

```python
pygame.transform.flip(img2, True, False)
```

要垂直翻转，请使用以下命令：

```python
pygame.transform.flip(img2, False, True)
```

在下面的示例中，pygame 徽标图像正常显示并双向翻转。首先从原始图像对象获取翻转表面，获取其 `Rect` 对象，然后构建它。要渲染水平翻转的图像，

```python
img1 = pygame.image.load('pygame.png')
img2 = img1
img2 = pygame.transform.flip(img2, True, False)
# inside event loop
rect2 = img2.get_rect()
rect2.center = 200, 150
screen.blit(img2, rect2)
```

### 例子

渲染原始 Pygame 徽标及其翻转图像的完整代码如下：

```python
import pygame

pygame.init()
screen = pygame.display.set_mode((400, 300))
pygame.display.set_caption("Flip image")
img1 = pygame.image.load('pygame.png')
img2 = img1
img3 = img1
img2 = pygame.transform.flip(img2, True, False)
img3 = pygame.transform.flip(img3, False, True)
done = False
bg = (127, 127, 127)
while not done:
    for event in pygame.event.get():
        screen.fill(bg)
        rect1 = img1.get_rect()
        rect1.center = 200, 50
        screen.blit(img1, rect1)
        rect2 = img2.get_rect()
        rect2.center = 200, 150
        screen.blit(img2, rect2)
        rect3 = img3.get_rect()
        rect3.center = 200, 250
        screen.blit(img3, rect3)
        if event.type == pygame.QUIT:
            done = True
    pygame.display.update()
```

### 输出

![原始 Pygame](img/f60dd4512e4934b6db446dca7d5263bc.png)

## rotate() 函数

`rotate()` 函数采用以下参数：

```python
rotate(Surface, angle)
```

### 例子

角度为负值时，表面沿顺时针方向旋转。

```python
import pygame

pygame.init()
screen = pygame.display.set_mode((400, 300))
pygame.display.set_caption("rotate image")
img1 = pygame.image.load('pygame.png')
img2 = img1
img3 = img1
img2 = pygame.transform.rotate(img2, 90)
img3 = pygame.transform.rotate(img3, -90)
done = False
bg = (127, 127, 127)
while not done:
    for event in pygame.event.get():
        screen.fill(bg)
        rect1 = img1.get_rect()
        rect1.center = 200, 50
        screen.blit(img1, rect1)
        rect2 = img2.get_rect()
        rect2.center = 100, 200
        screen.blit(img2, rect2)
        rect3 = img3.get_rect()
        rect3.center = 300, 200
        screen.blit(img3, rect3)
        if event.type == pygame.QUIT:
            done = True
    pygame.display.update()
```

### 输出

![原创 Pygame](img/4f4f398fb3bf819ab245475b7697bc8e.png)

## laplacian() 函数

`laplacian()` 函数提取表面对象的轮廓。该函数只接受一个参数，即图像对象本身。

### 例子

```python
import pygame
pygame.init()
screen = pygame.display.set_mode((400, 300))
pygame.display.set_caption("Laplacian of image")
img1 = pygame.image.load('pygame.png')
img2 = img1
img2 = pygame.transform.laplacian(img2)
done = False
bg = (127, 127, 127)
while not done:
    for event in pygame.event.get():
        screen.fill(bg)
        rect1 = img1.get_rect()
        rect1.center = 200, 50
        screen.blit(img1, rect1)
        rect2 = img2.get_rect()
        rect2.center = 200, 200
        screen.blit(img2, rect2)
        if event.type == pygame.QUIT:
            done = True
    pygame.display.update()
```

### 输出

![表面物体](img/1c6624c8be2be9858680757df5f19324.png)

## rotozoom() 函数

要使 `Surface` 对象随着鼠标移动而移动，请计算距图像中心的 x、y 坐标。我们还计算了鼠标中心距离 d。`atan2(y, x)` 数学函数可以找到旋转角度。我们需要将弧度转换为度数。根据鼠标中心的距离，我们计算比例参数。

```python
mouse = event.pos
x = mouse[0] - 200
y = mouse[1] - 150
d = math.sqrt(x ** 2 + y ** 2)
angle = math.degrees(-math.atan2(y, x))
scale = abs(5 * d / 400)
```

最后，我们使用 `rotozoom()` 函数执行组合旋转和缩放变换。

```python
rotozoom(Surface, angle, scale)
```

### 例子

以下代码渲染了可以根据鼠标移动旋转的 Pygame 徽标图像。

```python
import pygame, math
from pygame.locals import *
pygame.init()
screen = pygame.display.set_mode((400, 300))
pygame.display.set_caption("Move image with mouse")
img1 = pygame.image.load('pygame.png')
done = False
bg = (127, 127, 127)
while not done:
    for event in pygame.event.get():
        screen.fill(bg)
        if event.type == pygame.QUIT:
            done = True
        if event.type == MOUSEMOTION:
            mouse = event.pos
            x = mouse[0] - 200
            y = mouse[1] - 150
            d = math.sqrt(x ** 2 + y ** 2)
            angle = math.degrees(-math.atan2(y, x))
            scale = abs(5 * d / 400)
            img2 = pygame.transform.rotozoom(img1, angle, scale)
            rect = img2.get_rect()
            rect.center = (200, 150)
            screen.blit(img2, rect)
    pygame.display.update()
```

### 输出

运行上面的代码，尝试沿着显示窗口移动鼠标光标。图像应旋转并相应地缩小或放大。

![鼠标光标](img/4ed50768e5af80254163aeab23d80f07.png)