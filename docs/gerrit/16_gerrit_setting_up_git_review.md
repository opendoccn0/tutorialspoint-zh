# Gerrit - 设置 Git 审查

* * *

Git-review 可用于将 git 分支发送到 Gerrit 进行审核。您可以在项目目录中使用以下命令设置 gitreview。

```
$ git review -s

```

Git-review 可以用作配置 Git 克隆、将分支提交到 Gerrit、获取现有文件等的命令行工具。Git-review 默认情况下会查找名为 gerrit 的远程目录以与 Gerrit 一起使用。

如果 git-review 找到 Gerrit 远程，那么它会将分支提交到远程位置***的 HEAD:refs/for/master***，如果没有 Gerrit 远程访问，那么 git-review 会查找*. **gitreview***文件位于存储库的根目录，以及 gerrit 远程信息。

Git-review 在内部处理以下内容 -

*   它将检查远程存储库是否可以提交分支。

*   如果没有 Gerrit 远程访问，那么它将询问用户名并尝试再次访问存储库。

*   它将创建一个名为 gerrit 的远程访问，该访问指向 Gerrit。

*   它将安装 commit-msg 挂钩。