# GitLab - 创建备份

* * *

GitLab 允许使用简单的命令来备份存储库。在本章中，我们将讨论如何在 GitLab 中获取备份副本 -

**步骤 1** - 首先，使用 SSH（安全外壳）登录到您的 GitLab 服务器。

**步骤 2** - 使用以下命令创建 GitLab 的备份 -

```
sudo gitlab-rake gitlab:backup:create

```

![亚搏体育appGitLab创建备份](img/81059bce710ad1538b7470bcd2345057.png)

**步骤 3 - 您可以通过添加环境变量***SKIP*从备份中排除某些目录，如下所示 -

```
sudo gitlab-rake gitlab:backup:create SKIP = db,uploads

```

![亚搏体育appGitLab创建备份](img/9a595b583b73e184778daca327a2dc62.png)

**步骤 4 - 备份 tar 文件将在默认的***/var/opt/gitlab/backups*目录中创建。导航到此路径并输入*ls -l*以查看创建的备份文件 -

![亚搏体育appGitLab创建备份](img/2d98d57653841205adb07053298a37fe.png)