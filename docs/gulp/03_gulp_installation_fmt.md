# Gulp - 安装

本文提供了 Gulp 安装的分步过程。

## Gulp 的系统要求

*   `操作系统`- 跨平台
*   `浏览器支持`- IE (Internet Explorer 8+)、Firefox、Google Chrome、Safari、Opera

## 安装 Gulp

**步骤 1** - 我们需要 `Node.js` 来运行 Gulp 示例。要下载 `Node.js`，请打开[https://nodejs.org/en/](https://nodejs.org/en/)，您将看到如下所示的屏幕 -

![吞咽安装](img/0cd44a864e4daf3a8fceaca8b5b97283.png)

下载 zip 文件的最新功能版本。

**步骤 2** - 接下来，运行安装程序以在计算机上安装 `NodeJ`。

**步骤 3** - 您需要设置环境变量。

### 路径用户变量

*   右键单击我的电脑。
*   选择属性。
*   选择“高级”选项卡并单击“环境变量”。

![吞咽安装](img/cf0dbb4f911f6b154060e9a905b187ca.png)

*   在环境变量窗口下，双击 `PATH`，如下图所示。

![吞咽安装](img/647981e8d345b7b89a9073669481e764.png)

*   您将看到一个编辑用户变量窗口，如以下屏幕截图所示。在变量值字段中添加 `Node.js` 文件夹路径为 `C:\Program Files\nodejs\node_modules\npm`。如果已经为其他文件设置了路径，则需要在其后添加分号（;）并添加 `Node.js` 路径，如下图所示。

![吞咽安装](img/bd256472d75e2a2b1cb6f1a4a05180c0.png)

最后，单击“确定”按钮。

### 系统变量

*   在“系统变量”下，双击“路径”，如下图所示。

![吞咽安装](img/696df9749cb156279764fe7f739e96ba.png)

*   您将看到一个编辑系统变量窗口，如以下屏幕截图所示。在变量值字段中添加 `Node.js` 文件夹路径为 `C:\Program Files\nodejs\` 并单击“确定”，如以下屏幕截图所示。

![吞咽安装](img/db80eb3fdb474feca1357502497040c1.png)

**步骤 4** - 打开系统中的命令提示符并输入以下命令。它将显示已安装的 `Node.js` 版本。

```
node -v
```

![吞咽安装](img/9587500f6b4d8085bd2da6d667efd217.png)

**步骤 5** - 在命令提示符中，输入以下命令以显示用于安装模块的 `npm`（`Node.js` 包管理器）的版本。它将显示已安装的 `Node.js` 版本。

```
npm -v
```

![吞咽安装](img/a45ab0b88bb42431b4a3533b143bf43e.png)

**步骤 6** - 在命令提示符中，输入以下命令来安装 `Gulp`。添加“-g”标志可确保 `Gulp` 对任何项目全局可用。

```
npm install gulp -g
```

![吞咽安装](img/42286cbd483eabb3f495c1e63432ac5d.png)

**步骤 7** - 要验证 `Gulp` 是否已成功安装，请输入以下命令以显示 `Gulp` 版本。

```
gulp -v
```

![吞咽安装](img/84d9ee718243627a09968a5f07dfc517.png)