# Apache Ant 任务 - GZip

## 描述

Gzip 任务基于 GZip、BZip2 或 XZ 算法创建存档。仅当输出文件不存在或源较新时才会生成。

## 特性

| 先生编号 | 属性和描述 |
| --- | --- |
| 1 | `源代码`文件/集合到 gzip/bzip/xz。（强制的） |
| 2 | `目标文件`要创建的目标文件。（强制的） |

## 例子

### 用法

创建包含以下内容的 `build.xml`：

```xml
<?xml version="1.0"?>
<project name="TutorialPoint" default="info">
   <target name="info">
      <gzip src="test.txt" destfile="text.gz" />
      <echo>File archived.</echo>
   </target>
</project>
```

## 输出

在同一文件夹中创建包含一些内容的 `test.txt` 文件。现在在上面的构建文件上运行 `ant` 会产生以下输出：

```
F:\tutorialspoint\ant>ant
Buildfile: F:\tutorialspoint\ant\build.xml

info:
     [gzip] Building: F:\tutorialspoint\ant\text.gz
     [echo] File archived.

BUILD SUCCESSFUL
Total time: 0 seconds
```

您可以验证是否已创建 `text.gz` 文件。