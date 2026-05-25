# Git - 推送操作

* * *

Jerry 通过使用修改操作修改了他的上一次提交，并且他准备好推送更改。Push操作将数据永久存储到Git存储库中。推送操作成功后，其他开发者就可以看到Jerry的变化。

他执行 git log 命令来查看提交详细信息。

```
[jerry@CentOS project]$ git log

```

上述命令将产生以下结果：

```
commit d1e19d316224cddc437e3ed34ec3c931ad803958
Author: Jerry Mouse <jerry@tutorialspoint.com>
Date: Wed Sep 11 08:05:26 2013 +0530

Changed return type of my_strlen to size_t

```

在推送操作之前，他想查看自己的更改，因此他使用**git show**命令来查看自己的更改。

```
[jerry@CentOS project]$ git show d1e19d316224cddc437e3ed34ec3c931ad803958

```

上述命令将产生以下结果：

```
commit d1e19d316224cddc437e3ed34ec3c931ad803958
Author: Jerry Mouse <jerry@tutorialspoint.com>
Date: Wed Sep 11 08:05:26 2013 +0530

Changed return type of my_strlen to size_t

diff --git a/string.c b/string.c
new file mode 100644
index 0000000..7da2992
--- /dev/null
+++ b/string.c
@@ -0,0 +1,24 @@
+#include <stdio.h>
+
+size_t my_strlen(char *s)
+
{
   +
   char *p = s;
   +
   +
   while (*p)
   + ++p;
   + return (p -s );
   +
}
+
+int main(void)
+
{
   + int i;
   + char *s[] = 
   {
      + "Git tutorials",
      + "Tutorials Point"
      +
   };
   +
   +
   +
   for (i = 0; i < 2; ++i)
   printf("string lenght of %s = %lu\n", s[i], my_strlen(s[i]));
   +
   +
   return 0;
   +
}

```

杰瑞对他的改变感到满意，并准备好推动他的改变。

```
[jerry@CentOS project]$ git push origin master

```

上述命令将产生以下结果：

```
Counting objects: 4, done.
Compressing objects: 100% (3/3), done.
Writing objects: 100% (3/3), 517 bytes, done.
Total 3 (delta 0), reused 0 (delta 0)
To gituser@git.server.com:project.git
19ae206..d1e19d3 master −> master

```

Jerry的更改已成功推送到存储库；现在其他开发人员可以通过执行克隆或更新操作来查看他的更改。