# GitLab - 引用问题

* * *

GitLab 可以从提交消息中引用特定问题来解决特定问题。在本章中，我们将讨论如何在 GitLab 中引用问题 -

**步骤 1** - 要引用问题，您需要拥有已创建问题的问题编号。要创建问题，请参阅[创建问题](/gitlab/gitlab_create_issue.htm)章节。

**步骤 2** - 要查看创建的问题，请单击*问题*选项卡下的*列表*选项-

*![GitLab 参考问题](img/b259e8f010c6d42be338f008f7fc2842.png)

**步骤 3** - 在本地存储库中进行更改之前，请使用以下命令检查它是否是最新的 -

```
git checkout master && git pull

```

![GitLab 参考问题](img/9751a717437d13864d53a4c4fca8a319.png)

*git pull*命令从远程服务器下载最新更改并直接集成到当前工作文件中。

**步骤 4** - 现在，使用*git checkout*命令创建一个名为*issues-fix*的新分支-

 *```
git checkout -b issue-fix

```

![GitLab 参考问题](img/f4b0ad172b1c847a2304fbc0b0bf7fb9.png)

**步骤 5** - 现在，向*README.md*文件添加一些内容以修复错误 -

```
echo "fix this bug" >> README.md

```

**步骤 6** - 使用以下命令输入上述更改的提交消息 -

```
git commit -a

```

此命令打开以下屏幕，然后按键盘上的*Insert键为**问题修复*分支添加提交消息。

![GitLab 参考问题](img/0e963ed3e3f191ab3350bf2e71784d00.png)

现在按*Esc*键，然后按冒号 (:) 并输入*wq*以保存并退出屏幕。

**步骤 7** - 现在使用以下命令将分支推送到远程存储库 -

```
git push origin issue-fix

```

![GitLab 参考问题](img/90dded85bf29723417491c7b2337900c.png)

**步骤 8** - 登录您的 GitLab 帐户并创建新的合并请求。您可以参考[合并请求](/gitlab/gitlab_merge_requests.htm)章节来创建合并请求。

**步骤 9** - 创建合并请求后，您将被重定向到合并请求页面。当您单击*“关闭合并请求”按钮时（请参阅*[合并请求](/gitlab/gitlab_merge_requests.htm)章节的步骤（6）中的屏幕截图），您将在关闭合并请求后看到“已关闭”选项。

![GitLab 参考问题](img/16d8598118275e2fc5bb84f4dd78f616.png)**