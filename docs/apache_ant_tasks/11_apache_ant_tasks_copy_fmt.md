# Apache Ant 任务 - 复制

---

## 描述

复制任务将文件/资源集合复制到新文件或目录。仅当源文件比目标文件新或目标文件不存在时才会复制文件。

## 特性

| 序号 | 属性和描述 |
| :--- | :--- |
| 1 | `file` 要复制的文件。（强制的） |
| 2 | `preservelastmodified` 为复制的文件指定与原始源文件相同的上次修改时间。 |
| 3 | `tofile` 要复制到的文件。 |
| 4 | `todir` 要复制到的目录。 |
| 5 | `overwrite` 即使目标文件较新，也会覆盖现有文件。 |
| 6 | `force` 覆盖只读目标文件。 |
| 7 | `filter` 指示在复制期间是否应使用全局构建文件过滤器进行令牌过滤。 |
| 8 | `flatten` 忽略源文件的目录结构，将所有文件复制到 `todir` 属性指定的目录中。 |
| 9 | `includeemptydirs` 复制文件集中包含的所有空目录。 |
| 10 | `failonerror` 如果为 `false`，则当要复制的文件不存在或嵌套文件集之一指向不存在的目录或复制时发生错误时，记录一条警告消息，但不要停止构建。 |
| 11 | `quiet` 如果 `true` 且 `failonerror` 为 `false`，则当要复制的文件不存在或嵌套文件集之一指向不存在的目录或复制时发生错误时，不记录警告消息。 |
| 12 | `verbose` 记录正在复制的文件。 |
| 13 | `encoding` 过滤复制文件时采用的编码。 |
| 14 | `outputencoding` 写入文件时使用的编码。 |
| 15 | `enablemultiplemappings` 如果为 `true`，任务将处理给定源路径的所有映射。如果为 `false`，任务将仅处理第一个文件或目录。仅当存在映射器子元素时，此属性才相关。 |
| 16 | `granularity` 在确定文件过期之前留出的毫秒数。这是必需的，因为并非每个文件系统都支持跟踪上次修改时间到毫秒级别。如果源文件和目标文件位于时钟不同步的不同计算机上，这也很有用。 |

## 例子

### 用法

使用以下内容创建 `build.xml` 文件：

```xml
<?xml version="1.0"?>
<project name="TutorialPoint" default="info">
   <target name="info">
      <copy file="text.txt" tofile="textcopy.txt"></copy>
   </target>
</project>
```

上面的脚本会将当前目录中的文件 `text.txt` 复制为 `textcopy.txt`。

## 输出

在上面的构建文件上运行 `ant` 会产生以下输出：

```
F:\tutorialspoint\ant>ant
Buildfile: F:\tutorialspoint\ant\build.xml

info:
   [echo] Copying 1 file to F:\tutorialspoint\ant

BUILD SUCCESSFUL
Total time: 1 second
```