# Gerrit - 添加 SSH 密钥以与 Git 一起使用

* * *

您可以使用以下命令将 SSH 密钥添加到 Git -

*   **步骤 1** - 打开 Git Bash 并使用以下命令获取 ssh-agent。

```
$ eval 'ssh-agent'

```

*   **步骤 2** - 接下来，使用以下命令将 SSH 密钥添加到 ssh-agent

```
$ ssh-add ~/.ssh/id_rsa

```

*   **步骤 3** - 现在，使用以下命令运行 ssh，该命令与首次登录时使用的 SSH 指纹匹配。

```
$ ssh -p 29418 <user_name>@gerrit.wikimedia.org

```

![使用 Git 添加 SSH 密钥](img/90e90faf3a971e2a6261e890a6ffb6c0.png)

在上面的屏幕截图中，您可以看到***xyz123***是实例 shell 帐户名称，在创建 Gerrit 帐户时使用，***Abc123***是 Gerrit 帐户的用户名。