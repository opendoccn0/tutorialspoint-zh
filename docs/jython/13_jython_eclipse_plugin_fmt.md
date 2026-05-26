# Jython - Eclipse 插件

## 安装 PyDev 插件

PyDev 是 Eclipse IDE 的开源插件，支持使用 Python、Jython 以及 IronPython 进行项目开发。它托管在 [https://pydev.org](https://pydev.org/)。下面给出了在 Eclipse IDE 中安装 PyDev 插件的分步过程。

### 步骤 1
打开 Eclipse IDE 并从“帮助”菜单中选择“安装新软件”选项。

![安装新软件](img/dc717908d2212adf8319cdea7385e41a.png)

### 步骤 2
在使用标签前面的文本框中输入 `http://pydev.org/updates` 并单击“添加”。选择列表中的所有可用条目，然后单击“下一步”。向导将需要几分钟时间来完成安装，并且会提示 IDE 重新启动。

![可用软件](img/b3f07ae27f2b6f6f90c4a9954f8be1f4.png)

### 步骤 3
现在从“窗口”菜单中选择“首选项”选项。首选项对话框将打开，如下所示。

![优先](img/d6926be3b16de635f2e1eecf062d0dcf.png)

### 步骤 4
展开“解释器”节点并在左侧窗格中选择“Jython 解释器”。在右侧窗格中，单击“新建”以提供 `jython.jar` 文件的路径。

![Jython 罐子](img/35a03d54f9392b2b8648de0b5542825f.png)

现在我们已准备好使用 Eclipse 启动 Jython 项目。