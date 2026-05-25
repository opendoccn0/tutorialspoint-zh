# Gerrit - 配置 Git-Review

* * *

Gerrit建立在Git版本控制系统之上，它从其他主机提取代码，推送代码更改，提交代码供审查等。Git的默认远程名称是origin，我们告诉git-review使用这个使用以下命令命名*“origin” 。*

```
$ git config --global gitreview.remote origin

```