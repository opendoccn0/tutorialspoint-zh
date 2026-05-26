# Gerrit - 安装 Git-Review

您可以通过在不同平台上安装`git-review`来使用 Gerrit ，如本章所述。

## Windows

在 Windows 中，您可以按照以下步骤中列出的方式安装 `git-review`。

**步骤 1** - 首先安装[Python](https://www.python.org/downloads/)以安装 `git-review`。

![Python安装](img/98b358ab235b70e3445db61fcb335ac1.png)

**步骤 2** - 将 Python 安装保留在默认目录（如 `C:\Python27`）中，而不是安装在任何其他目录中。

**步骤 3** - 接下来，使用路径`C:\Python27\;C:\Python27\Scripts\;`设置 Python 脚本目录的环境变量。

```
git_review_install
```

**步骤 4** - 在 2.7 版本中，Python 将自动安装 `pip`。对于旧版本的 Python 2.7，您可以按照此[链接](https://pip.pypa.io/en/latest/installing/#install-or-upgrade-pip)中的说明安装 `pip` 。

**步骤 5** - 运行打开的 Git Bash 并使用以下命令安装 `git-review`。

```
$ pip install git-review
```

## Linux

在 Linux 中，您可以按照以下步骤所述安装 `git-review` -

**步骤1** Linux平台的用户没有共享主机的root访问权限。因此，如果没有 root 访问权限，您可以使用以下命令在用户目录中本地安装 `git-review` -

```
virtualenv --python=/usr/bin/python2.6 virtualenv
virtualenv/bin/pip install git-review==1.21
```

**步骤 2** - 您可以使用两种方式扩展本地二进制文件的路径 -

```
PATH=$PATH:~/virtualenv/bin/
PATH=~/virtualenv/bin/:$PATH
```

**步骤 3** - 现在，使用以下命令设置 Gerrit 的工作。

```
git review -s
 or
~/virtualenv/bin/git-review -s
```

**步骤 4** - 通过 root 访问权限，可以使用以下命令安装 `git-review`。

```
sudo apt-get install git-review
```

**步骤 5** - 如果安装 Python 后没有`apt-get`，则使用以下命令。

```
$ sudo easy_install pip
$ sudo pip install git-review==1.21
```

**步骤 6** - 运行以下命令以使用 Gerrit。

```
git review -s
```

## Mac OS X

在 Mac 中，您可以使用以下步骤安装 `git-review`。

**步骤 1** - 从此链接安装 Homebrew [。](https://coolestguidesontheplanet.com/installing-homebrew-on-os-x-el-capitan-10-11-package-manager-for-unix-apps/)

**步骤 2** - 接下来，使用以下命令安装 `git-review`。

```
brew install git-review
```