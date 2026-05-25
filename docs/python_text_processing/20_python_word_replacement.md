# Python-单词替换

* * *

替换完整字符串或字符串的一部分是文本处理中非常频繁的需求。Replace **()**方法返回字符串的副本，其中出现的旧值已被新值替换，可以选择将替换次数限制为最大。

**以下是Replace()**方法的语法-

```
str.replace(old, new[, max])

```

## 参数

*   **old** - 这是要替换的旧子字符串。

*   **new** - 这是新的子字符串，它将替换旧的子字符串。

*   **max** - 如果给出了此可选参数 max，则仅替换第一个出现的计数。

此方法返回字符串的副本，其中所有出现的子字符串 old 都被 new 替换。如果给出了可选参数 max，则仅替换第一个出现的计数。

## 例子

以下示例显示了replace()方法的用法。

```
str = "this is string example....wow!!! this is really string"
print (str.replace("is", "was"))
print (str.replace("is", "was", 3))

```

## 结果

当我们运行上面的程序时，它会产生以下结果 -

```
thwas was string example....wow!!! thwas was really string
thwas was string example....wow!!! thwas is really string

```

## 替换忽略大小写

```
import re
sourceline  = re.compile("Tutor", re.IGNORECASE)

Replacedline  = sourceline.sub("Tutor","Tutorialspoint has the best tutorials for learning.")
print (Replacedline)

```

当我们运行上面的程序时，我们得到以下输出 -

```
Tutorialspoint has the best Tutorials for learning.

```