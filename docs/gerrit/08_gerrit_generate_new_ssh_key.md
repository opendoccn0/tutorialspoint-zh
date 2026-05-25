# Gerrit - 生成新的 SSH 密钥

* * *

SSH 代表*Secure Shell*，有时也代表*Secure Socket Shell*协议，用于从远程计算机安全地访问网络服务。您可以设置 SSH 密钥以在计算机和 Gerrit 之间提供可靠的连接。

您可以在 Git Bash 中使用以下命令检查本地计算机上现有的 SSH 密钥 -

```
$ ls ~/.ssh

```

单击 Enter 按钮后，您将看到现有的 SSH 密钥，如下图所示 -

![SSH 密钥现有](img/e0d6192067e91161e3e869c0d22b1502.png)

如果您没有找到任何现有的 SSH 密钥，则需要创建一个新的 SSH 密钥。

## 生成新的 SSH 密钥

您可以在 Git Bash 中使用以下命令生成新的 SSH 密钥进行身份验证 -

```
$ ssh-keygen -t rsa -C "your_email@mail.com"

```

如果您已经有 SSH 密钥，则不要生成新密钥，因为它们将被覆盖。仅当您已使用 Git Bash 安装了 Git 时，才可以使用*ssh-keygen命令。*

当您运行上述命令时，它将在*~/.ssh*目录中创建 2 个文件。

*   **~/.ssh/id_rsa** - 它是私钥或识别密钥。

*   **~/.ssh/id_rsa.pub** - 这是一个公共电视。