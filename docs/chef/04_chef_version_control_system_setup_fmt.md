# Chef - 版本控制系统设置

使用版本控制系统是基础设施自动化的基本组成部分。版本控制系统有`SVN`、`CVS`、`GIT`等多种。由于`GIT`在`Chef`社区中很受欢迎，我们将使用`GIT`设置。

**注意** - 不要将基础设施构建为没有版本控制系统的代码。

## 在 Windows 上

**步骤 1** - 从[www.git-scm.org](https://git-scm.com/)下载`Windows`安装程序并按照安装步骤操作。

**步骤 2** - 注册`GitHub`上的中央存储库。

**步骤 3** - 将`ssh`密钥上传到`GitHub`帐户，以便可以轻松地与其交互。有关`ssh`密钥的详细信息，请访问以下链接[https://help.github.com/articles/generating-ssh-keys](https://help.github.com/articles/connecting-to-github-with-ssh/)。

**步骤 4** - 最后通过访问[https://github.com/new](https://github.com/new)并使用`Chef-repo`的名称在`github`帐户上创建一个存储库。

在实际开始编写一本说明书之前，可以在开发盒上设置一个初始`GIT`存储库，并克隆`Opscode`提供的空存储库。

**步骤 1** - 下载`Opscode Chef`存储库空结构。

```bash
$ wget https://github.com/opscode/chef-repo/tarball/master
```

**步骤 2** - 提取焦油球。

```bash
$ tar –xvf master
```

**步骤 3** - 重命名目录。

```bash
$ mv opscode-chef-repo-2c42c6a/ chef-repo
```

**步骤 4** - 将当前工作目录更改为`Chef repo`。

```bash
$ cd chef-repo
```

**步骤 5** - 初始化一个新的`get`存储库。

```bash
$ git init.
```

**步骤 6** - 连接到`git hub`上的存储库。

```bash
$ git remote add origin git@github.com:vipin022/chef-
```

**步骤 7** - 将本地存储库推送到`github`。

```bash
$ git add.
$ git commit –m “empty repo structure added”
$ git push –u origin maste
```

通过使用上述过程，您将获得一个空的`Chef`存储库。然后您可以开始开发食谱和食谱。完成后，您可以将更改推送到`GitHub`。