# Apache Ant 任务 - 长度

* * *

## 描述

长度任务显示或设置包含字符串、文件或一个或多个嵌套资源集合的长度信息的属性。也可以作为条件使用。

## 特性

| 先生编号 | 属性和描述 |
| 1 | **财产**要设置的属性。 |
| 2 | **模式**文件长度模式；当所有结果值是所有包含资源的长度之和时；当每个任务输出每个包含的资源的绝对路径和长度时，每行一个。 |
| 3 | **文件**要报告其长度的单个文件。 |
| 4 | **资源**要报告其长度的单个资源（使用扩展属性处理）。 |
| 5 | **细绳**要报告其长度的字符串。 |
| 6 | **修剪**操作字符串时是否修剪。 |
| 7 | **长度**比较长度。 |
| 8 | **什么时候**比较类型：equal、eq、greater、gt、less、lt、ge（大于或等于）、ne（不等于）、le（小于或等于）。 |

## 例子

## 用法

使用以下内容创建 build.xml -

```
<?xml version="1.0"?>
<project name="TutorialPoint" default="info">
   <length string="tutorialspoint" property="text.size"/>
   <target name="info">            
      <echo message="${text.size}"/>
   </target>
</project>

```

## 输出

在上面的构建文件上运行 Ant 会产生以下输出 -

```
F:\tutorialspoint\ant>ant
Buildfile: F:\tutorialspoint\ant\build.xml

info:
   [echo] 14

BUILD SUCCESSFUL
Total time: 0 seconds

```