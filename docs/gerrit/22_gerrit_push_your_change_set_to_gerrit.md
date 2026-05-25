# Gerrit - 将您的变更集推送到 Gerrit

* * *

***您可以使用git-review***命令提交补丁以供审核。***可以通过运行git review -R***命令将更改集推送到 Gerrit，如以下屏幕截图所示。

![将更改推送到 Gerrit](img/f4b689acd4182c37f15db2599f955389.png)

***-R***选项通知 git-review 在将 git 更改提交给 Gerrit 之前不要完成 rebase。

您可以使用以下命令将代码提交到其他分支而不是主分支。

```
git review name_of_branch

```

还可以使用以下命令将代码提交到不同的遥控器。

```
git review -r name_of_remote

```