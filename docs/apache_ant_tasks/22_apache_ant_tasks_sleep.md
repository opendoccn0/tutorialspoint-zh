# Apache Ant 任务 - 睡眠

* * *

## 描述

睡眠任务用于短暂睡眠，当构建或部署过程需要任务之间的间隔时非常有用。

## 特性

| 先生编号 | 属性和描述 |
| 1 | **小时**增加睡眠时间的小时数。 |
| 2 | **分钟**增加睡眠时间的分钟数。 |
| 3 | **秒数**添加到睡眠时间的秒数。 |
| 4 | **毫秒**添加到睡眠时间的毫秒数。 |
| 5 | **失败错误**控制是否在错误时中断构建的标志。 |

## 例子

### 用法

使用以下内容创建 build.xml -

```
<?xml version="1.0"?>
<project name="TutorialPoint" default="info">
   <target name="info">
      <sleep seconds="2"/>
   </target>
</project>

```

## 输出

在上面的构建文件上运行 Ant 会产生以下输出 -

```
F:\tutorialspoint\ant>ant
Buildfile: F:\tutorialspoint\ant\build.xml

info:

BUILD SUCCESSFUL
Total time: 2 seconds

```