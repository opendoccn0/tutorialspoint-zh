# Git - 不同的平台

* * *

GNU/Linux 和 Mac OS 使用**换行符 (LF)**或新行作为行结束符，而 Windows 使用**换行符和回车符 (LFCR)**组合来表示行结束符。

为了避免由于这些行结束差异而导致不必要的提交，我们必须配置 Git 客户端以将相同的行结束写入 Git 存储库。

对于Windows系统，我们可以配置Git客户端在签出时将行尾转换为**CRLF**格式，并在提交操作时将其转换回**LF格式。**以下设置将满足需要。

```
[tom@CentOS project]$ git config --global core.autocrlf true

```

对于 GNU/Linux 或 Mac OS，我们可以配置 Git 客户端在执行签出操作时将行结尾从**CRLF**转换为**LF 。**

```
[tom@CentOS project]$ git config --global core.autocrlf input

```