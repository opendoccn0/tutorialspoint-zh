# Apache Ant 任务 - MkDir

## 描述

Mkdir 任务创建一个目录。必要时还会创建不存在的父目录。如果目录已经存在，则不执行任何操作。

## 特性

| 先生编号 | 属性和描述 |
| --- | --- |
| 1 | `目录`要创建的目录。 |

## 例子

### 用法

使用以下内容创建`build.xml` -

```xml
<?xml version="1.0"?>
<project name="TutorialPoint" default="info">
   <mkdir dir="dist"/>
   <target name="info">
   </target>
</project>
```

## 输出

在上面的构建文件上运行`ant`会产生以下输出 -

```
F:\tutorialspoint\ant>ant
Buildfile: F:\tutorialspoint\ant\build.xml
   [mkdir] Created dir: F:\tutorialspoint\ant\dist

info:

BUILD SUCCESSFUL
Total time: 0 seconds
```