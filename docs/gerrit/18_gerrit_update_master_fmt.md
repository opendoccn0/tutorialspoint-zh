# Gerrit - 更新大师

您可以使用以下命令使 `master` 分支保持最新状态。`git pull` 命令从另一个本地分支获取或与另一个存储库集成。

```
git pull origin master
```

![Gerrit 更新大师](img/347349fcfb68992b65d938734e07cf63.png)

*   该命令将从原始远程（要从中获取的远程 URL）、`master` 分支拉取更改，并将更改合并到本地签出分支。
*   源主机是最后从源拉取的缓存副本。
*   `git pull` 是 `git fetch`（从远程存储库获取新提交）和 `git merge`（将新提交集成到本地分支）的组合。
*   `git pull` 默认情况下会将本地分支与远程分支合并。