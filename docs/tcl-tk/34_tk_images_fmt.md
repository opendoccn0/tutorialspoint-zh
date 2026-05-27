# Tk - 图像

图像小部件用于创建和操作图像。创建图像的语法如下 -

```
image create type name options
```

在上面的语法中，类型是照片或位图，名称是图像标识符。

## 选项

下表列出了可用于图像创建的选项 -

| 先生。 | 语法和描述 |
| --- | --- |
| 1 | `-file 文件名` 图像文件名的名称。 |
| 2 | `- 身高数字` 用于设置小部件的高度。 |
| 3 | `-宽度数字` 设置小部件的宽度。 |
| 4 | `-数据字符串` 采用 Base 64 编码字符串的图像。 |

图像小部件的一个简单示例如下所示 -

```
#!/usr/bin/wish

image create photo imgobj -file "/Users/rajkumar/Desktop/F Drive/pictur/vb/Forests/
   680049.png" -width 400 -height 400 
pack [label .myLabel]
.myLabel configure -image imgobj
```

当我们运行上面的程序时，我们将得到以下输出 -

![图片示例](img/8a82c0209140c75b70dddcde55ce6750.png)

## 图像功能

下表列出了图像的可用功能 -

| 先生。 | 语法和描述 |
| --- | --- |
| 1 | `图片删除 imageName` 从内存和相关小部件中直观地删除图像。 |
| 2 | `图像高度 imageName` 返回图像的高度。 |
| 3 | `图片宽度 图片名称` 返回图像的宽度。 |
| 4 | `图片类型 图片名称` 返回图像的类型。 |
| 5 | `图像名称` 返回内存中的图像列表。 |

使用上述图像小部件命令的简单示例如下所示 -

```
#!/usr/bin/wish

image create photo imgobj -file "/Users/rajkumar/images/680049.png"
   -width 400 -height 400 
pack [label .myLabel]
.myLabel configure -image imgobj
puts [image height imgobj]
puts [image width imgobj]
puts [image type imgobj]
puts [image names]
image delete imgobj
```

一旦执行`image delete imgobj`命令，图像将从视觉上从内存中删除。在控制台中，输出将如下所示 -

```
photo
imgobj ::tk::icons::information ::tk::icons::error ::tk::icons::
warning ::tk::icons::question
```