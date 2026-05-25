# Gerrit - 添加您的 SSH 密钥

* * *

您可以将 SSH 密钥添加到进一步讨论的不同平台上的 ssh-agent。

## Linux

在Linux系统上使用以下命令添加SSH密钥

```
cat /home/<local-user>/.ssh/id_rsa.pub

```

## Windows

打开 GIT GUI 并转到“**帮助”→“显示 SSH 密钥”**，如下图所示。

![添加 SSH 密钥](img/69173dd2d33f585e50320ee67330a0f9.png)

然后，单击“**复制到剪贴板”**按钮，将密钥复制到剪贴板。

![添加 SSH 密钥](img/f3f393953670573d561562e6659617d0.png)

## 苹果

在 Mac OS X 中，您可以使用以下命令将*id_rsa.pub*内容复制到剪贴板。

```
$ pbcopy < ~/.ssh/id_rsa.pub

```