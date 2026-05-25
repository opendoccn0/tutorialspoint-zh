# Gerrit - 创建一个分支

* * *

您可以使用以下命令在本地计算机上创建分支。

```
$ git checkout -b name_of_branch origin/master

```

上述命令创建一个新分支，如以下屏幕截图所示。

![Gerrit 创建新分支](img/afbd3e6e0280d3a7d3d7ba41119354eb.png)

在这里，我们使用**branch123**作为新的本地分支。您可以使用以下命令显示“master”中的新分支。

```
$ git branch

```

上述命令产生的结果如下面的屏幕截图所示。

![Gerrit 创建新分支1](img/2b7ab4e5c6149da90b03584ccaec6349.png)

*Git checkout*在分支之间导航，更新工作目录中的文件，并通知 Git 记录该分支上的提交。