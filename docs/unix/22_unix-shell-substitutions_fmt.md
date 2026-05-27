# Unix / Linux - Shell 替换

## 什么是替代？

当 shell 遇到包含一个或多个特殊字符的表达式时，它会执行替换。

### 例子

这里，变量的打印值被替换为它的值。同时，`\n` 被替换为新行 -

[现场演示](http://tpcg.io/OFDBZ1)
```sh
#!/bin/sh

a=10
echo -e "Value of a is $a \n"
```

您将收到以下结果。这里的 `-e` 选项启用反斜杠转义的解释。

```
Value of a is 10
```

以下是没 `-e` 选项的结果 -

```
Value of a is 10\n
```

以下转义序列可用于 `echo` 命令 -

| 序号 | 转义序列与描述 |
|------|----------------|
| 1 | `\` 反斜杠 |
| 2 | `\a` 警报（响铃） |
| 3 | `\b` 退格键 |
| 4 | `\c` 抑制尾随换行符 |
| 5 | `\f` 换页 |
| 6 | `\n` 新行 |
| 7 | `\r` 回车 |
| 8 | `\t` 水平制表符 |
| 9 | `\v` 垂直制表符 |

您可以使用 `-E` 选项禁用反斜杠转义的解释（默认）。

您可以使用 `-n` 选项来禁用新行的插入。

## 命令替换

命令替换是 shell 执行一组给定命令然后用其输出替换命令的机制。

### 句法

当命令给出时执行命令替换 -

```
`command`
```

执行命令替换时，请确保使用反引号，而不是单引号字符。

### 例子

命令替换通常用于将命令的输出分配给变量。以下每个示例都演示了命令替换 -

[现场演示](http://tpcg.io/YVfKUs)
```sh
#!/bin/sh

DATE=`date`
echo "Date is $DATE"

USERS=`who | wc -l`
echo "Logged in user are $USERS"

UP=`date ; uptime`
echo "Uptime is $UP"
```

执行后，您将收到以下结果 -

```
Date is Thu Jul  2 03:59:57 MST 2009
Logged in user are 1
Uptime is Thu Jul  2 03:59:57 MST 2009
03:59:57 up 20 days, 14:03,  1 user,  load avg: 0.13, 0.07, 0.15
```

## 变量替换

变量替换使 shell 程序员能够根据变量的状态来操作变量的值。

下表列出了所有可能的替换 -

| 序号 | 替换形式与说明 |
|------|----------------|
| 1 | `${var}` 替换 `var` 的值。 |
| 2 | `${var:-word}` 如果 `var` 为 null 或未设置，则 `word` 将替换 `var`。`var` 的值不会改变。 |
| 3 | `${var:=word}` 如果 `var` 为 null 或未设置，则 `var` 将设置为 `word` 的值。 |
| 4 | `${var:?message}` 如果 `var` 为 null 或未设置，则 `message` 将打印到标准错误。这将检查变量设置是否正确。 |
| 5 | `${var:+word}` 如果设置了 `var`，则 `word` 将替换 `var`。`var` 的值不会改变。 |

### 例子

以下示例显示了上述替换的各种状态 -

[现场演示](http://tpcg.io/5XMYM6)
```sh
#!/bin/sh

echo ${var:-"Variable is not set"}
echo "1 - Value of var is ${var}"

echo ${var:="Variable is not set"}
echo "2 - Value of var is ${var}"

unset var
echo ${var:+"This is default value"}
echo "3 - Value of var is $var"

var="Prefix"
echo ${var:+"This is default value"}
echo "4 - Value of var is $var"

echo ${var:?"Print this message"}
echo "5 - Value of var is ${var}"
```

执行后，您将收到以下结果 -

```
Variable is not set
1 - Value of var is
Variable is not set
2 - Value of var is Variable is not set

3 - Value of var is
This is default value
4 - Value of var is Prefix
Prefix
5 - Value of var is Prefix
```