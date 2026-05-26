# Python Pillow - 使用图像模块

为了显示图像，Pillow库使用其中的图像类。Pillow包内的图像模块包含一些重要的内置功能，例如加载图像或创建新图像等。

## 打开、旋转和显示图像

要加载图像，我们只需从Pillow导入图像模块并调用`Image.open()`，传递图像文件名。

我们将不调用Pillow模块，而是调用PIL模块，以使其向后兼容名为Python Imaging Library (PIL)的旧模块。这就是为什么我们的代码以`from PIL import Image`而不是`from Pillow import Image`开头。

接下来，我们将通过调用`Image.open()`函数来加载图像，该函数返回`Image`对象数据类型的值。我们对图像对象所做的任何修改都可以使用`save()`方法保存到图像文件中。我们使用`Image.open()`收到的图像对象稍后可用于调整大小、裁剪、绘制或对此`Image`对象调用其他图像操作方法。

### 例子

下面的例子演示了使用python Pillow来旋转图像 -

```python
from PIL import Image
#Open image using Image module
im = Image.open("images/cuba.jpg")
#Show actual Image
im.show()
#Show rotated Image
im = im.rotate(45)
im.show()
```

### 输出

如果将上述程序保存为Example.py并执行，它将使用标准PNG显示实用程序显示原始图像和旋转图像，如下所示 -

**实际图像**

![原来的](img/16a9a02dffd4f409680524686eb6682a.png)

**旋转图像（45度）**

![旋转图像](img/15f4a242d26b58ba591c0a6103874107.png)

## 图像模块属性

`Image`类的实例具有一些属性。让我们尝试通过例子来理解其中的一些 -

### `Image.filename`

该函数用于获取图像的文件名或路径。

```python
>>>image = Image.open('beach1.jpg')
>>> image.filename
'beach1.jpg'
```

### `Image.format`

该函数返回图像文件的文件格式，如“JPEG”、“BMP”、“PNG”等。

```python
>>> image = Image.open('beach1.jpg')
>>>
>>> image.format
'JPEG'
```

### `Image.mode`

它用于获取图像使用的像素格式。典型值为“1”、“L”、“RGB”或“CMYK”。

```python
>>> image.mode
'RGB'
```

### `Image.size`

它返回由图像的高度和宽度组成的元组。

```python
>>> image.size
(1280, 721)
```

### `Image.width`

它仅返回图像的宽度。

```python
>>> image.width
```

### `Image.height`

它仅返回图像的高度。

```python
>>> image.height
```

### `Image.info`

它返回一个保存与图像关联的数据的字典。

```python
>>> image.info
{'jfif': 257, 'jfif_version': (1, 1), 'dpi': (300, 300), 'jfif_unit': 1, 'jfif_density': (300, 300), 'exif': b"Exif\x00\x00MM\x00*\x00\x00\x00
....
....
\xeb\x00\x00'\x10\x00\x00\xd7\xb3\x00\x00\x03\xe8"}
```

### `Image.palette`

它返回调色板表（如果有）。

```python
>>> image.palette
```

上面的输出 - 无