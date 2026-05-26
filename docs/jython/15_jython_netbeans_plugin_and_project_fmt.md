# Jython - NetBeans 插件和项目

可通过`nbPython`插件获得对 NetBeans 的 Python 和 Jython 支持。从以下 URL 下载插件 - [http://plugins.netbeans.org/plugin/56795](http://plugins.netbeans.org/plugin/56795)。将下载的存档解压缩到某个文件夹中。例如 - `d:\nbplugin`。要安装 NetBeans 插件，请按照以下步骤操作。

`步骤 1` - 启动`Netbeans IDE`，然后转到“工具/插件”以打开插件管理器。选择“已下载”选项卡并浏览到下载文件已解压缩的文件夹。NetBeans 窗口将出现，如下所示。

![Netbeans 集成开发环境](img/ddd66e5f2e916bbd58e094e88e1e379b.png)

`步骤 2` - 下一步是选择所有`.nbm`文件并单击打开。

![NBM](img/a10628f41e0d50053606e297d8ffa584.png)

`步骤 3` - 单击“安装”按钮。

![安装按钮](img/c616315ccd9a9ddaafb0721495e35cba.png)

`步骤 4` - 接受以下许可协议以继续。

![协议](img/b39aa0f03ade0db7ad9bdafa178deb54.png)

忽略有关插件来源不受信任的警告并重新启动 IDE 以继续。

## NetBeans 中的 Jython 项目

重新启动后，通过选择“文件/新建”启动新项目。`Python`类别现在将在类别列表中可用。选择它继续。

![类别](img/5790035c5622e553f8d114a3797badc1.png)

如果系统安装了`Python`，则会自动检测其版本并显示在`Python`平台下拉列表中。但是，`Jython`将不会被列出。单击“管理”按钮进行添加。

![Python](img/fdee928610602aa2bd20803eb242c920.png)

单击“新建”按钮添加平台名称和`Jython`可执行文件的路径。

![Jython 可执行文件](img/ae265539765311e16df6af023650c25f.png)

`Jython`现在将出现在平台列表中。从下拉列表中选择，如以下屏幕截图所示。

![下拉列表](img/2b271df2058f2d2338595e42ef0c6422.png)

现在我们可以在下一个窗口中填写项目名称、位置和主文件。

![项目名](img/1ec1815a936e1e65d0c5650f72e61325.png)

项目结构将显示在 NetBeans IDE 的项目窗口中，并且模板 Python 代码将显示在编辑器窗口中。

![项目窗口](img/8aa57547a096da6cc4d856df5ad2691f.png)

![模板 Python 代码](img/9137a0155b26f456d8723f589dbe5080.png)

构建并执行`Jython`项目，在 NetBeans IDE 的输出窗口中获得以下结果。

![输出窗口](img/ff6cfc4e32ea2672be36b8cbdb24bee1.png)

```
if (condVar > someVal) {console.log("xxx")}
```