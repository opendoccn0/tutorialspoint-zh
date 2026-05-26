# 子进程监控

正如我们所看到的，每当我们使用`fork()`从程序创建子进程时，都会发生以下情况 -

*   当前进程现在成为父进程
*   新进程成为子进程

如果父进程比子进程早完成任务然后退出或退出，会发生什么情况？现在谁将是子进程的父进程？子进程的父进程是`init`进程，它是第一个启动所有任务的进程。

为了监视子进程的执行状态，检查子进程是否正在运行或停止，或者检查执行状态等，使用了`wait()`系统调用及其变体。

让我们考虑一个示例程序，其中父进程不等待子进程，这导致`init`进程成为子进程的新父进程。

### 文件名：`parentprocess_nowait.c`

```c
#include<stdio.h>

int main() {
   int pid;
   pid = fork();

   // Child process
   if (pid == 0) {
      system("ps -ef");
      sleep(10);
      system("ps -ef");
   } else {
      sleep(3);
   }
   return 0;
}
```

## 编译和执行步骤

```
UID         PID   PPID  C STIME TTY          TIME CMD
root          1      0  0 Jan20 ?        00:00:00 `/bin/sh /usr/bin/mysqld_safe`
mysql       101      1  0 Jan20 ?        00:04:41 `/usr/libexec/mysqld --basedir=/usr --datadir=/var/lib/mysql --plugin-dir=/usr/lib64/mysql/plugin --user=mysql --log-error=/var/log/mariadb/mariadb.log --pid-file=/run/mariadb/mariadb.pid --socket=/var/lib/mysql/mysql.sock`
3108506    5445      0  0 Jan22 ?        00:01:19 `[/sbin/klogd -c ] <defunct>`
4688328    5446      0  0 Jan22 ?        00:01:19 `[/sbin/klogd -c ] <defunct>`
4688328   21894      0  0 Jan22 ?        00:01:19 `[/sbin/klogd -c ] <defunct>`
3108506   21895      0  0 Jan22 ?        00:01:19 `[/sbin/klogd -c ] <defunct>`
4688328   27309      0  0 Jan22 ?        00:00:00 `[/sbin/klogd -c ] <defunct>`
3108506   27311      0  0 Jan22 ?        00:00:00 `[/sbin/klogd -c ] <defunct>`
8295652   32407      0  0 Jan20 ?        00:00:39 `/sbin/klogd -c 1 -x -x`
4688328   49830      0  0 Jan20 ?        00:00:18 `/sbin/klogd -c 1 -x -x`
3108506   50854      0  0 Jan20 ?        00:00:18 `/sbin/klogd -c 1 -x -x`
4688328   64936      0  0 Jan22 ?        00:00:59 `[/sbin/klogd -c ] <defunct>`
3108506   64937      0  0 Jan22 ?        00:00:59 `[/sbin/klogd -c ] <defunct>`
4688328   67563      0  0 Jan22 ?        00:00:59 `[/sbin/klogd -c ] <defunct>`
5942779   68128      0  0 Jan22 ?        00:00:07 `/sbin/klogd -c 1 -x -x`
3108506   68238      0  0 Jan22 ?        00:00:59 `[/sbin/klogd -c ] <defunct>`
4688328   68999      0  0 Jan22 ?        00:00:14 `[/sbin/klogd -c ] <defunct>`
3108506   69212      0  0 Jan22 ?        00:00:14 `[/sbin/klogd -c ] <defunct>`
4688328   74090      0  0 Jan22 ?        00:00:00 `[/sbin/klogd -c ] <defunct>`
3108506   74091      0  0 Jan22 ?        00:00:00 `[/sbin/klogd -c ] <defunct>`
4688328   74298      0  0 Jan22 ?        00:01:19 `[/sbin/klogd -c ] <defunct>`
3108506   74299      0  0 Jan22 ?        00:01:19 `[/sbin/klogd -c ] <defunct>`
6327201   74901      0  0 Jan20 ?        00:00:38 `/sbin/klogd -c 1 -x -x`
6327201   77274      0  0 Jan20 ?        00:00:27 `/sbin/klogd -c 1 -x -x`
7528790   78621      0  0 Jan20 ?        00:00:33 `/sbin/klogd -c 1 -x -x`
7528790   80536      0  0 Jan20 ?        00:01:09 `[/sbin/klogd -c ] <defunct>`
6327201   80542      0  0 Jan20 ?        00:01:09 `[/sbin/klogd -c ] <defunct>`
4688328   82050      0  0 Jan22 ?        00:01:59 `[/sbin/klogd -c ] <defunct>`
3108506   82051      0  0 Jan22 ?        00:01:59 `[/sbin/klogd -c ] <defunct>`
7528790   84116      0  0 Jan20 ?        00:00:27 `/sbin/klogd -c 1 -x -x`
7528790   84136      0 19 Jan20 ?        21:13:38 `/sbin/klogd -c 1 -x -x`
7528790   84140      0  0 Jan20 ?        00:00:28 `/sbin/klogd -c 1 -x -x`
3108506   84395      0  0 Jan22 ?        00:00:29 `[/sbin/klogd -c ] <defunct>`
4688328   84396      0  0 Jan22 ?        00:00:29 `[/sbin/klogd -c ] <defunct>`
5942779   84397      0  0 Jan22 ?        00:00:29 `[/sbin/klogd -c ] <defunct>`
3108506   84928      0  0 Jan22 ?        00:00:29 `[/sbin/klogd -c ] <defunct>`
4688328   84929      0  0 Jan22 ?        00:00:29 `[/sbin/klogd -c ] <defunct>`
5942779   84930      0  0 Jan22 ?        00:00:30 `[/sbin/klogd -c ] <defunct>`
7528790   84970      0  0 Jan20 ?        00:00:34 `/sbin/klogd -c 1 -x -x`
3108506   85787      0  0 Jan22 ?        00:00:14 `[/sbin/klogd -c ] <defunct>`
4688328   85789      0  0 Jan22 ?        00:00:14 `[/sbin/klogd -c ] <defunct>`
5942779   86368      0  0 Jan22 ?        00:00:14 `[/sbin/klogd -c ] <defunct>`
5942779   86402      0  0 Jan22 ?        00:00:14 `[/sbin/klogd -c ] <defunct>`
5942779   87027      0  0 Jan22 ?        00:00:14 `[/sbin/klogd -c ] <defunct>`
7528790   87629      0  0 Jan20 ?        00:00:39 `/sbin/klogd -c 1 -x -x`
7528790   87719      0  0 Jan20 ?        00:00:27 `/sbin/klogd -c 1 -x -x`
4688328   88138      0  0 Jan22 ?        00:00:14 `[/sbin/klogd -c ] <defunct>`
4688328   88140      0  0 Jan22 ?        00:00:14 `[/sbin/klogd -c ] <defunct>`
5942779   89353      0 99 Jan22 ?        2-07:35:14 `/sbin/klogd -c 1 -x -x`
5942779   91836      0  0 Jan22 ?        00:00:00 `[/sbin/klogd -c ] <defunct>`
4688328  125358      0  0 Jan22 ?        00:01:19 `[/sbin/klogd -c ] <defunct>`
3108506  125359      0  0 Jan22 ?        00:01:19 `[/sbin/klogd -c ] <defunct>`
4688328  127456      0  0 Jan22 ?        00:01:19 `[/sbin/klogd -c ] <defunct>`
3108506  127457      0  0 Jan22 ?        00:01:19 `[/sbin/klogd -c ] <defunct>`
8023807  163891      0  0 05:41 ?        00:00:00 `main`
8023807  164130      0  0 05:41 ?        00:00:00 `sh -c cd /home/cg/root/8023807; timeout 10s main`
8023807  164136 164130  0 05:41 ?        00:00:00 `timeout 10s main`
8023807  164137 164136  0 05:41 ?        00:00:00 `main`
8023807  164138 164137  0 05:41 ?        00:00:00 `main`
8023807  164139 164138  0 05:41 ?        00:00:00 `ps -ef`
UID         PID   PPID  C STIME TTY          TIME CMD
root          1      0  0 Jan20 ?        00:00:00 `/bin/sh /usr/bin/mysqld_safe`
mysql       101      1  0 Jan20 ?        00:04:41 `/usr/libexec/mysqld --basedir=/usr --datadir=/var/lib/mysql --plugin-dir=/usr/lib64/mysql/plugin --user=mysql --log-error=/var/log/mariadb/mariadb.log --pid-file=/run/mariadb/mariadb.pid --socket=/var/lib/mysql/mysql.sock`
3108506    5445      0  0 Jan22 ?        00:01:19 `[/sbin/klogd -c ] <defunct>`
4688328    5446      0  0 Jan22 ?        00:01:19 `[/sbin/klogd -c ] <defunct>`
4688328   21894      0  0 Jan22 ?        00:01:19 `[/sbin/klogd -c ] <defunct>`
3108506   21895      0  0 Jan22 ?        00:01:19 `[/sbin/klogd -c ] <defunct>`
4688328   27309      0  0 Jan22 ?        00:00:00 `[/sbin/klogd -c ] <defunct>`
3108506   27311      0  0 Jan22 ?        00:00:00 `[/sbin/klogd -c ] <defunct>`
8295652   32407      0  0 Jan20 ?        00:00:39 `/sbin/klogd -c 1 -x -x`
4688328   49830      0  0 Jan20 ?        00:00:18 `/sbin/klogd -c 1 -x -x`
3108506   50854      0  0 Jan20 ?        00:00:18 `/sbin/klogd -c 1 -x -x`
4688328   64936      0  0 Jan22 ?        00:00:59 `[/sbin/klogd -c ] <defunct>`
3108506   64937      0  0 Jan22 ?        00:00:59 `[/sbin/klogd -c ] <defunct>`
4688328   67563      0  0 Jan22 ?        00:00:59 `[/sbin/klogd -c ] <defunct>`
5942779   68128      0  0 Jan22 ?        00:00:07 `/sbin/klogd -c 1 -x -x`
3108506   68238      0  0 Jan22 ?        00:00:59 `[/sbin/klogd -c ] <defunct>`
4688328   68999      0  0 Jan22 ?        00:00:14 `[/sbin/klogd -c ] <defunct>`
3108506   69212      0  0 Jan22 ?        00:00:14 `[/sbin/klogd -c ] <defunct>`
4688328   74090      0  0 Jan22 ?        00:00:00 `[/sbin/klogd -c ] <defunct>`
3108506   74091      0  0 Jan22 ?        00:00:00 `[/sbin/klogd -c ] <defunct>`
4688328   74298      0  0 Jan22 ?        00:01:19 `[/sbin/klogd -c ] <defunct>`
3108506   74299      0  0 Jan22 ?        00:01:19 `[/sbin/klogd -c ] <defunct>`
6327201   74901      0  0 Jan20 ?        00:00:38 `/sbin/klogd -c 1 -x -x`
6327201   77274      0  0 Jan20 ?        00:00:27 `/sbin/klogd -c 1 -x -x`
7528790   78621      0  0 Jan20 ?        00:00:33 `/sbin/klogd -c 1 -x -x`
7528790   80536      0  0 Jan20 ?        00:01:09 `[/sbin/klogd -c ] <defunct>`
6327201   80542      0  0 Jan20 ?        00:01:09 `[/sbin/klogd -c ] <defunct>`
4688328   82050      0  0 Jan22 ?        00:01:59 `[/sbin/klogd -c ] <defunct>`
3108506   82051      0  0 Jan22 ?        00:01:59 `[/sbin/klogd -c ] <defunct>`
7528790   84116      0  0 Jan20 ?        00:00:27 `/sbin/klogd -c 1 -x -x`
7528790   84136      0 19 Jan20 ?        21:13:48 `/sbin/klogd -c 1 -x -x`
7528790   84140      0  0 Jan20 ?        00:00:28 `/sbin/klogd -c 1 -x -x`
3108506   84395      0  0 Jan22 ?        00:00:29 `[/sbin/klogd -c ] <defunct>`
4688328   84396      0  0 Jan22 ?        00:00:29 `[/sbin/klogd -c ] <defunct>`
5942779   84397      0  0 Jan22 ?        00:00:29 `[/sbin/klogd -c ] <defunct>`
3108506   84928      0  0 Jan22 ?        00:00:29 `[/sbin/klogd -c ] <defunct>`
4688328   84929      0  0 Jan22 ?        00:00:29 `[/sbin/klogd -c ] <defunct>`
5942779   84930      0  0 Jan22 ?        00:00:30 `[/sbin/klogd -c ] <defunct>`
7528790   84970      0  0 Jan20 ?        00:00:34 `/sbin/klogd -c 1 -x -x`
3108506   85787      0  0 Jan22 ?        00:00:14 `[/sbin/klogd -c ] <defunct>`
4688328   85789      0  0 Jan22 ?        00:00:14 `[/sbin/klogd -c ] <defunct>`
5942779   86368      0  0 Jan22 ?        00:00:14 `[/sbin/klogd -c ] <defunct>`
5942779   86402      0  0 Jan22 ?        00:00:14 `[/sbin/klogd -c ] <defunct>`
5942779   87027      0  0 Jan22 ?        00:00:14 `[/sbin/klogd -c ] <defunct>`
7528790   87629      0  0 Jan20 ?        00:00:39 `/sbin/klogd -c 1 -x -x`
7528790   87719      0  0 Jan20 ?        00:00:27 `/sbin/klogd -c 1 -x -x`
4688328   88138      0  0 Jan22 ?        00:00:14 `[/sbin/klogd -c ] <defunct>`
4688328   88140      0  0 Jan22 ?        00:00:14 `[/sbin/klogd -c ] <defunct>`
5942779   89353      0 99 Jan22 ?        2-07:35:24 `/sbin/klogd -c 1 -x -x`
5942779   91836      0  0 Jan22 ?        00:00:00 `[/sbin/klogd -c ] <defunct>`
4688328  125358      0  0 Jan22 ?        00:01:19 `[/sbin/klogd -c ] <defunct>`
3108506  125359      0  0 Jan22 ?        00:01:19 `[/sbin/klogd -c ] <defunct>`
4688328  127456      0  0 Jan22 ?        00:01:19 `[/sbin/klogd -c ] <defunct>`
3108506  127457      0  0 Jan22 ?        00:01:19 `[/sbin/klogd -c ] <defunct>`
8023807  164138      0  0 05:41 ?        00:00:00 `main`
8023807  164897 164138  0 05:41 ?        00:00:00 `ps -ef`
```

**注意**：观察父进程 PID 为 94，子进程 PID 为 95。父进程退出后，子进程的 PPID 从 94 更改为 1（init 进程）。

以下是监视子进程的系统调用的变体：

*   `wait()`
*   `waitpid()`
*   `waitid()`

`wait()` 系统调用将等待子进程之一终止并在缓冲区中返回其终止状态，如下所述。

```c
#include <sys/types.h>
#include <sys/wait.h>

pid_t wait(int *status);
```

如果成功，此调用将返回终止子进程的进程 ID；如果失败，则返回 -1。`wait()` 系统调用挂起当前进程的执行并无限期地等待，直到其子进程之一终止。子进程的终止状态可在 `status` 中找到。

让我们修改之前的程序，让父进程现在等待子进程。

```c
/* 文件名：parentprocess_waits.c */
#include<stdio.h>

int main() {
   int pid;
   int status;
   pid = fork();

   // Child process
   if (pid == 0) {
      system("ps -ef");
      sleep(10);
      system("ps -ef");
      return 3; //exit status is 3 from child process
   } else {
      sleep(3);
      wait(&status);
      printf("In parent process: exit status from child is decimal %d, hexa %0x\n", status, status);
   }
   return 0;
}
```

## 编译和执行步骤

```
UID         PID   PPID  C STIME TTY          TIME CMD
root          1      0  0 Jan20 ?        00:00:00 /bin/sh /usr/bin/mysqld_safe
mysql       101      1  0 Jan20 ?        00:04:42 /usr/libexec/mysqld --basedir=/usr --datadir=/var/lib/mysql --plugin-dir=/usr/lib64/mysql/plugin --user=mysql --log-error=/var/log/mariadb/mariadb.log --pid-file=/run/mariadb/mariadb.pid --socket=/var/lib/mysql/mysql.sock
3108506    5445      0  0 Jan22 ?        00:01:19 [/sbin/klogd -c ] <defunct>
4688328    5446      0  0 Jan22 ?        00:01:19 [/sbin/klogd -c ] <defunct>
4688328   21894      0  0 Jan22 ?        00:01:19 [/sbin/klogd -c ] <defunct>
3108506   21895      0  0 Jan22 ?        00:01:19 [/sbin/klogd -c ] <defunct>
4688328   27309      0  0 Jan22 ?        00:00:00 [/sbin/klogd -c ] <defunct>
3108506   27311      0  0 Jan22 ?        00:00:00 [/sbin/klogd -c ] <defunct>
8295652   32407      0  0 Jan20 ?        00:00:39 /sbin/klogd -c 1 -x -x
4688328   49830      0  0 Jan20 ?        00:00:18 /sbin/klogd -c 1 -x -x
3108506   50854      0  0 Jan20 ?        00:00:18 /sbin/klogd -c 1 -x -x
4688328   64936      0  0 Jan22 ?        00:00:59 [/sbin/klogd -c ] <defunct>
3108506   64937      0  0 Jan22 ?        00:00:59 [/sbin/klogd -c ] <defunct>
4688328   67563      0  0 Jan22 ?        00:00:59 [/sbin/klogd -c ] <defunct>
5942779   68128      0  0 Jan22 ?        00:00:07 /sbin/klogd -c 1 -x -x
3108506   68238      0  0 Jan22 ?        00:00:59 [/sbin/klogd -c ] <defunct>
4688328   68999      0  0 Jan22 ?        00:00:14 [/sbin/klogd -c ] <defunct>
3108506   69212      0  0 Jan22 ?        00:00:14 [/sbin/klogd -c ] <defunct>
4688328   74090      0  0 Jan22 ?        00:00:00 [/sbin/klogd -c ] <defunct>
3108506   74091      0  0 Jan22 ?        00:00:00 [/sbin/klogd -c ] <defunct>
4688328   74298      0  0 Jan22 ?        00:01:19 [/sbin/klogd -c ] <defunct>
3108506   74299      0  0 Jan22 ?        00:01:19 [/sbin/klogd -c ] <defunct>
6327201   74901      0  0 Jan20 ?        00:00:38 /sbin/klogd -c 1 -x -x
6327201   77274      0  0 Jan20 ?        00:00:27 /sbin/klogd -c 1 -x -x
7528790   78621      0  0 Jan20 ?        00:00:33 /sbin/klogd -c 1 -x -x
7528790   80536      0  0 Jan20 ?        00:01:09 [/sbin/klogd -c ] <defunct>
6327201   80542      0  0 Jan20 ?        00:01:09 [/sbin/klogd -c ] <defunct>
4688328   82050      0  0 Jan22 ?        00:01:59 [/sbin/klogd -c ] <defunct>
3108506   82051      0  0 Jan22 ?        00:01:59 [/sbin/klogd -c ] <defunct>
7528790   84116      0  0 Jan20 ?        00:00:27 /sbin/klogd -c 1 -x -x
7528790   84136      0 19 Jan20 ?        21:19:39 /sbin/klogd -c 1 -x -x
7528790   84140      0  0 Jan20 ?        00:00:28 /sbin/klogd -c 1 -x -x
3108506   84395      0  0 Jan22 ?        00:00:29 [/sbin/klogd -c ] <defunct>
4688328   84396      0  0 Jan22 ?        00:00:29 [/sbin/klogd -c ] <defunct>
5942779   84397      0  0 Jan22 ?        00:00:29 [/sbin/klogd -c ] <defunct>
3108506   84928      0  0 Jan22 ?        00:00:29 [/sbin/klogd -c ] <defunct>
4688328   84929      0  0 Jan22 ?        00:00:29 [/sbin/klogd -c ] <defunct>
5942779   84930      0  0 Jan22 ?        00:00:30 [/sbin/klogd -c ] <defunct>
7528790   84970      0  0 Jan20 ?        00:00:34 /sbin/klogd -c 1 -x -x
3108506   85787      0  0 Jan22 ?        00:00:14 [/sbin/klogd -c ] <defunct>
4688328   85789      0  0 Jan22 ?        00:00:14 [/sbin/klogd -c ] <defunct>
5942779   86368      0  0 Jan22 ?        00:00:14 [/sbin/klogd -c ] <defunct>
5942779   86402      0  0 Jan22 ?        00:00:14 [/sbin/klogd -c ] <defunct>
5942779   87027      0  0 Jan22 ?        00:00:14 [/sbin/klogd -c ] <defunct>
7528790   87629      0  0 Jan20 ?        00:00:39 /sbin/klogd -c 1 -x -x
7528790   87719      0  0 Jan20 ?        00:00:27 /sbin/klogd -c 1 -x -x
4688328   88138      0  0 Jan22 ?        00:00:14 [/sbin/klogd -c ] <defunct>
4688328   88140      0  0 Jan22 ?        00:00:14 [/sbin/klogd -c ] <defunct>
5942779   89353      0 99 Jan22 ?        2-07:41:15 /sbin/klogd -c 1 -x -x
5942779   91836      0  0 Jan22 ?        00:00:00 [/sbin/klogd -c ] <defunct>
4688328  125358      0  0 Jan22 ?        00:01:19 [/sbin/klogd -c ] <defunct>
3108506  125359      0  0 Jan22 ?        00:01:19 [/sbin/klogd -c ] <defunct>
4688328  127456      0  0 Jan22 ?        00:01:19 [/sbin/klogd -c ] <defunct>
3108506  127457      0  0 Jan22 ?        00:01:19 [/sbin/klogd -c ] <defunct>
8023807  191762      0  0 05:47 ?        00:00:00 sh -c cd /home/cg/root/8023807; timeout 10s main
8023807  191768 191762  0 05:47 ?        00:00:00 timeout 10s main
8023807  191769 191768  0 05:47 ?        00:00:00 main
8023807  191770 191769  0 05:47 ?        00:00:00 main
8023807  192193      0  0 05:47 ?        00:00:00 sh -c cd /home/cg/root/8023807; timeout 10s main
8023807  192199 192193  0 05:47 ?        00:00:00 timeout 10s main
8023807  192200 192199  0 05:47 ?        00:00:00 main
8023807  192201 192200  0 05:47 ?        00:00:00 main
8023807  192202 192201  0 05:47 ?        00:00:00 ps -ef
```

**注意**：即使子进程返回退出状态 3，为什么父进程将其视为 768。状态存储在高位字节中，因此它以十六进制格式存储为 0X0300，十进制为 768。正常终止如下：

| 高阶字节（位 8 至 15） | 低位字节（位 0 至 7） |
| --- | --- |
| 退出状态（0 到 255） | 0 |

`wait()` 系统调用有局限性，例如它只能等到下一个子进程退出。如果我们需要等待特定的子进程，则无法使用 `wait()`，但是可以使用 `waitpid()` 系统调用。

`waitpid()` 系统调用将等待指定的子进程终止并在缓冲区中返回其终止状态，如下所述。

```c
#include <sys/types.h>
#include <sys/wait.h>

pid_t waitpid(pid_t pid, int *status, int options);
```

上述调用成功时返回终止子进程的进程 ID，失败时返回 -1。`waitpid()` 系统调用挂起当前进程的执行并无限期等待，直到指定的子进程（根据 `pid` 值）终止。子项的终止状态可在 `status` 中找到。

`pid` 的值可以是以下之一：

*   `< -1` - 等待进程组 ID 等于 `pid` 绝对值的任何子进程。
*   `-1` - 等待任何子进程，相当于 `wait()` 系统调用。
*   `0` - 等待其进程组 ID 等于调用进程的进程组 ID 的任何子进程。
*   `>0` - 等待进程 ID 等于 `pid` 值的任何子进程。

默认情况下，`waitpid()` 系统调用仅等待终止的子进程，但可以使用 `options` 参数修改此默认行为。

现在让我们以一个程序为例，等待一个特定进程及其进程 ID。

## waitpid_test.c

```c
#include<stdio.h>
#include<unistd.h>
#include<sys/types.h>
#include<sys/wait.h>

int main() {
   int pid;
   int pids[3];
   int status;
   int numprocesses = 0;
   int total_processes = 3;
   while (numprocesses < total_processes) {
      pid = fork();

      // Child process
      if (pid == 0) {
         printf("In child process: process id is %d\n", getpid());
         sleep(5);
         return 4;
      } else {
         pids[numprocesses] = pid;
         numprocesses++;
         printf("In parent process: created process number: %d\n", pid);
      }
   }

   // Waiting for 3rd child process
   waitpid(pids[total_processes - 1], &status, 0);
   if (WIFEXITED(status) != 0) {
      printf("process %d exited normally\n", pids[total_processes - 1]);
      printf("exit status from child is %d\n", WEXITSTATUS(status));
   } else {
      printf("process %d not exited normally\n", pids[total_processes - 1]);
   }
   return 0;
}
```

编译并执行后，输出结果如下。

```
In child process: process id is 32528
In parent process: created process number: 32528
In child process: process id is 32529
In parent process: created process number: 32528
In parent process: created process number: 32529
In child process: process id is 32530
In parent process: created process number: 32528
In parent process: created process number: 32529
In parent process: created process number: 32530
process 32530 exited normally
exit status from child is 4
```

现在，让我们检查 `waitid()` 系统调用。该系统调用等待子进程改变状态。

```c
#include <sys/wait.h>

int waitpid(idtype_t idtype, id_t id, siginfo_t *infop, int options);
```

上述系统调用等待子进程更改状态，并且此调用会挂起当前/调用进程，直到其任何子进程更改其状态。参数`infop`用于记录子进程的当前状态。如果进程已经更改其状态，则此调用立即返回。

`idtype`的值可以是以下之一 -

*   `P_PID` - 等待进程 ID 等于 `id` 的任何子进程。
*   `P_PGID` - 等待任何进程组 ID 等于 `id` 的子进程。
*   `P_ALL` - 等待任何子进程并且 `id` 被忽略。

`options` 参数用于指定哪个状态发生变化，这可以通过按位或运算与下面提到的标志来形成 -

*   `WCONTINUED` - 返回任何已停止并已继续的子项的状态。
*   `WEXITED` - 等待进程退出。
*   `WNOHANG` - 立即返回。
*   `WSTOPPED` - 收到信号后等待任何已停止的子进程并返回状态。

如果该调用由于其子级之一的状态更改而返回且使用了 `WNOHANG`，则返回 0。如果出现错误，它会返回 –1，并设置适当的错误编号。

## waitid_test.c

```c
#include<stdio.h>
#include<unistd.h>
#include<sys/types.h>
#include<sys/wait.h>

int main() {
   int pid;
   int pids[3];
   int status;
   int numprocesses = 0;
   int total_processes = 3;
   siginfo_t siginfo;
   while (numprocesses < total_processes) {
      pid = fork();

      // Child process
      if (pid == 0) {
         printf("In child process: process id is %d\n", getpid());
         sleep(5);
         return 2;
      } else {
         pids[numprocesses] = pid;
         numprocesses++;
         printf("In parent process: created process number: %d\n", pid);
      }
   }

   // Waiting for 3rd child process
   status = waitid(P_PID, pids[total_processes - 1], &siginfo, WEXITED);
   if (status == -1) {
      perror("waitid error");
      return 1;
   }
   printf("Info received from waitid is: ");
   printf("PID of child: %d, real user id of child: %d\n", siginfo.si_pid, siginfo.si_uid);
   return 0;
}
```

上述程序执行并编译后，结果如下。

```
In child process: process id is 35390
In parent process: created process number: 35390
In child process: process id is 35391
In parent process: created process number: 35390
In parent process: created process number: 35391
In child process: process id is 35392
In parent process: created process number: 35390
In parent process: created process number: 35391
In parent process: created process number: 35392
Info received from waitid is: PID of child: 35392, real user id of child: 4581875
```