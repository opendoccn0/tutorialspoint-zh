# GitLab - Git 命令

* * *

## 描述

Git 命令用于与其他开发人员轻松共享和组合代码。

## Git 命令

以下是一些可用于使用 Git 的基本 Git 命令 -

可以使用以下命令检查 Git 的版本 -

```
$ git --version

```

添加 Git 用户名和电子邮件地址，以便在提交信息时识别作者。使用以下命令设置用户名：

```
$ git config --global user.name "USERNAME"

```

输入用户名后，使用以下命令验证输入的用户名 -

```
$ git config --global user.name

```

接下来，使用以下命令设置电子邮件地址 -

```
$ git config --global user.email "email_address@example.com"

```

您可以将输入的电子邮件地址验证为 -

```
$ git config --global user.email

```

使用以下命令检查输入的信息 -

```
$ git config --global --list

```

您可以使用以下命令提取对主分支所做的最新更改 -

```
$ git checkout master

```

您可以使用以下命令获取工作目录的最新更改 -

```
$ git pull origin NAME-OF-BRANCH -u

```

这里，NAME-OF-BRANCH 可以是“master”或任何其他现有分支。

使用以下命令创建一个新分支 -

```
$ git checkout -b branch-name

```

您可以使用以下命令从一个分支切换到另一分支：

```
$ git checkout branch-name

```

使用以下命令检查对文件所做的更改 -

```
$ git status

```

您将看到红色的变化，并将文件添加到暂存中：

```
$ git add file-name

```

或者您可以将所有文件添加到暂存中：

```
$ git add *

```

现在使用以下命令将更改发送到主分支 -

```
$ git push origin branch-name

```

使用以下命令删除所有更改，除了未暂存的内容 -

```
$ git checkout .

```

您可以使用以下命令删除所有更改以及未跟踪的文件：

```
$ git clean -f

```

要将不同的分支与主分支合并，请使用以下命令 -

```
$git checkout branch-name
$ git merge master 

```

您还可以使用以下命令将主分支与创建的分支合并 -

```
$git checkout master
$ git merge branch-name 

```