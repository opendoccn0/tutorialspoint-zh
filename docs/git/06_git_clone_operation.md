# Git - 克隆操作

* * *

我们在 Git 服务器上有一个裸存储库，Tom 也推送了他的第一个版本。现在，Jerry 可以查看他的更改。克隆操作创建远程存储库的实例。

Jerry 在他的主目录中创建一个新目录并执行克隆操作。

```
[jerry@CentOS ~]$ mkdir jerry_repo

[jerry@CentOS ~]$ cd jerry_repo/

[jerry@CentOS jerry_repo]$ git clone gituser@git.server.com:project.git

```

上述命令将产生以下结果。

```
Initialized empty Git repository in /home/jerry/jerry_repo/project/.git/
remote: Counting objects: 3, done.
Receiving objects: 100% (3/3), 241 bytes, done.
remote: Total 3 (delta 0), reused 0 (delta 0)

```

Jerry 将目录更改为新的本地存储库并列出其目录内容。

```
[jerry@CentOS jerry_repo]$ cd project/

[jerry@CentOS jerry_repo]$ ls
README

```