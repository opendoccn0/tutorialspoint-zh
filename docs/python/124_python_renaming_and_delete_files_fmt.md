# Python - 重命名和删除文件

## os模块介绍

Python `os`模块提供了帮助您执行文件处理操作的方法，例如重命名和删除文件。

要使用该模块，您需要先导入它，然后才能调用任何相关函数。

## 重命名()方法

`rename()` 方法有两个参数：当前文件名和新文件名。

### 句法

```
os.rename(current_file_name, new_file_name)
```

### 例子

以下是将现有文件“test1.txt”重命名为“test2.txt”的示例 -

```
#!/usr/bin/python3
import os
# Rename a file from test1.txt to test2.txt
os.rename( "test1.txt", "test2.txt" )
```

## 删除()方法

您可以使用`remove()` 方法通过提供要删除的文件的名称作为参数来删除文件。

### 句法

```
os.remove(file_name)
```

### 例子

以下是删除现有文件“test2.txt”的示例 -

```
#!/usr/bin/python3
import os
# Delete file test2.txt
os.remove("text2.txt")
```