# GitLab - 变基操作

* * *

## 描述

Rebase 是当您使用长时间运行的分支时将*master*合并到分支的一种方法。

## Rebase操作步骤

**步骤 1** - 转到项目目录并使用*git checkout命令创建一个名为**rebase-example*的新分支-

*![GitLab 变基操作](img/2b2b92a887842c3fc501403d40be9bbe.png)

标志*-b*表示新分支名称。

**步骤 2** - 现在，创建一个新文件并向该文件添加一些内容，如下所示 -

![GitLab 变基操作](img/7c59f83d6a598e3c163ae9e51321a619.png)

内容“Welcome to Tutorialspoint”将添加到*rebase_file.md*文件中。

**步骤 3** - 将新文件添加到工作目录并将更改与消息一起存储到存储库（通过使用*git commit*命令），如下所示 -

![GitLab 变基操作](img/73178bcd193a0761b34da5a430a93327.png)

标志*-m*用于在提交上添加消息。

**步骤 4** - 现在，切换到“master”分支。您可以使用*git checkout*命令获取远程分支（*master*是分支名称） -

*![GitLab 变基操作](img/60d031cef4993b9d555b98509727dcd0.png)

**步骤 5** - 接下来，创建另一个新文件，向该文件添加一些内容并将其提交到*主*分支中。

![GitLab 变基操作](img/17b9244db66088ec2f9a8b291a936d3b.png)

**步骤 6** - 切换到*rebase 分支*以提交*master*分支。

![GitLab 变基操作](img/d0d9b22c98a8b8e1720e7102cccd0d55.png)

**步骤 7** - 现在，您可以使用*git rebase命令将**master*分支的提交合并到*rebase-branch* -

*![GitLab 变基操作](img/8d1db8478da8051381c04eb396f40c33.png)***