# 进程组、会话和作业控制

在本章中，我们将熟悉进程组、会话和作业控制。

## 进程组

进程组是一个或多个进程的集合。进程组由共享相同进程组标识符（`PGID`）的一个或多个进程组成。进程组 ID (`PGID`) 与进程 ID 具有相同类型 (`pid_t`)。进程组有一个进程组领导者，它是创建该组的进程，其进程ID成为该组的进程组ID。

## 会话

它是各种进程组的集合。

## 作业控制

这允许 shell 用户同时执行多个命令（或作业），一个在前台，所有命令都在后台。还可以将作业从前台移至后台，反之亦然。

让我们借助使用 shell (`BASH`) 的示例程序来理解这一点。

- 用于执行名为 `basic_commands.sh` 的基本命令（`date`、`echo`、`sleep` 和 `cal`）的 Shell 脚本（在 `BASH` 中）
- 用于执行基本命令（`ps`、`echo`）的 Shell 脚本（`BASH` 中）

```bash
#!/bin/bash
#basic_commands.sh

date
echo "Now sleeping for 250 seconds, so that testing job control functionality is smooth"
sleep 250
cal
```

```bash
#!/bin/bash
#process_status.sh

ps
echo "Now sleeping for 200 seconds, so that testing job control functionality is smooth"
sleep 200
ps
```

使用 `chmod` 命令赋予文件执行权限。默认情况下，普通文件只会获得读写权限，而不会获得执行权限。

要停止当前正在运行的进程，需要输入 `CTRL+Z`。这会给你一个工作号码。作业可以在前台或后台恢复。如果需要，要在前台恢复作业，请使用 `fg` 命令。如果需要，要在后台恢复作业，请使用 `bg` 命令。通过使用它，它将仅运行最后停止的进程。如果您想启动上次停止的进程以外的进程怎么办？只需在 `fg` 或 `bg` 之后使用作业编号（例如 `bg %2` 或 `bg %3` 等）。如果正在后台运行的作业，您可以在前台运行任何其他任务。要获取作业列表，请使用命令 `jobs`。也可以使用 `CTRL+C` 或 `Kill` 命令终止进程。您可以在使用 `kill` 命令时传递作业号。

检查以下输出，其中演示了停止作业、将作业从前台移动到后台（反之亦然）、终止作业等。

```
chmod u+x basic_commands.sh
chmod u+x process_status.sh

./basic_commands.sh
Wed Jul 5 18:30:27 IST 2017
Now sleeping for 250 seconds, so that testing job control functionality is smooth
^Z
[1]+ Stopped ./basic_commands.sh
./process_status.sh
PID   TTY   TIME     CMD
2295  pts/1 00:00:00 bash
4222  pts/1 00:00:00 basic_commands.
4224  pts/1 00:00:00 sleep
4225  pts/1 00:00:00 process_status.
4226  pts/1 00:00:00 ps
Now sleeping for 200 seconds, so that testing job control functionality is smooth
^Z
[2]+ Stopped      ./process_status.sh
jobs
[1]- Stopped      ./basic_commands.sh
[2]+ Stopped      ./process_status.sh
fg
./process_status.sh
^Z
[2]+ Stopped      ./process_status.sh
fg %2
./process_status.sh
^Z
[2]+ Stopped      ./process_status.sh
fg %1
./basic_commands.sh
^Z
[1]+ Stopped      ./basic_commands.sh

jobs
[1]+ Stopped      ./basic_commands.sh
[2]- Stopped      ./process_status.sh

bg %2
[2]- ./process_status.sh &
fg
./basic_commands.sh
^Z
[1]+ Stopped      ./basic_commands.sh
jobs
[1]+ Stopped      ./basic_commands.sh
[2]- Running      ./process_status.sh &
fg %2
./process_status.sh
^Z
[2]+ Stopped      ./process_status.sh
jobs
[1]- Stopped      ./basic_commands.sh
[2]+ Stopped      ./process_status.sh
kill %1 %2
[1]- Stopped      ./basic_commands.sh
[2]+ Stopped      ./process_status.sh

[1]- Terminated   ./basic_commands.sh
[2]+ Terminated   ./process_status.sh
```