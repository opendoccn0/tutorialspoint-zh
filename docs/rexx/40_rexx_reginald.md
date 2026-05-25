# 雷克斯 - 雷金纳德

* * *

Reginald 是另一个 Rexx 解释器，由 Jeff Glantt 开发，并对 Rexx 程序的运行方式进行了一些自定义。在本节中，我们将了解如何安装 Reginald 并在其中运行一些 Rexx 程序。

## 环境设置

第一步是环境设置，即下载 Reginald 文件。这可以通过以下网站链接完成 - [http://www.manmrk.net/tutorials/rexx/Reginald/win32/rxusrw32.htm](http://www.manmrk.net/tutorials/rexx/Reginald/win32/rxusrw32.htm)

![雷金纳德](img/c55c1210034aeeee70c00701ec3273a7.png)

下载完成并启动安装程序后，下一个屏幕将允许您选择安装位置。

单击“安装”按钮继续。

![安装雷金纳德](img/e94f44cec8f1c2029deaf396f74d9bbb.png)

完成后，我们现在可以开始在 Reginald 解释器中运行一个示例程序。创建一个简单的程序，如下所示。

```
/* Main program */ 
say 'Hello' 

```

然后运行以下命令 -

```
RxLaunch.exe main.rexx 

```

然后您将得到以下输出。该程序现在将在雷金纳德解释器中运行。

![雷金纳德翻译](img/f9b6ffb2a734e51b845795567bd29315.png)

## 其他可用功能

除了正常的 Rexx 命令之外，Reginald 还有一些专为 Windows 操作系统量身定制的特定命令。DriveMap 就是这样的命令之一 -

### 行车地图

此功能提供有关驱动器的信息。

**语法**-

```
Drivemap(,options) 

```

**参数**-

**选项**- 这些是关键字列表，可用于获取本地计算机驱动器上的各种信息。

**返回值**

包含驱动器信息的字符串值。

**示例**-

```
/* Main program */ 
say 'Drives on system : ' DriveMap(,'FIXED') 

```

如果运行上述程序，您将得到以下输出。此输出取决于系统的不同。

```
List of disk drives :  C:\ D:\ 

```