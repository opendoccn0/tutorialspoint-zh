# PhantomJS - 文件系统模块属性

* * *

文件系统模块有许多 API 来处理文件和目录。您可以创建/写入和删除文件/目录。**要开始使用文件系统模块，您必须需要对fs 模块的**引用。

```
var fs = require('fs');

```

文件系统模块有两个可用属性：**分隔符**和**工作目录**。让我们详细了解它们。

## 分隔器

它告诉您用于文件路径的分隔符。

*   对于 Windows：**\**
*   对于 Linux：**/**

### 句法

其语法如下 -

```
fs.seperator

```

### 例子

```
var fs = require('fs');
console.log(fs.seperator);
phantom.exit();

```

上述程序生成以下**输出**。

```
undefined

```

## 工作目录

工作目录是 PhantomJS 执行的目录。

### 句法

其语法如下 -

```
var fs = require('fs');
fs.workingDirectory;

```

### 例子

```
var fs = require('fs');
console.log(fs.workingDirectory);
phantom.exit();

```

上述程序生成以下**输出**。

```
C:/phantomjs/bin

```