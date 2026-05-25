# Clojure - 环境

使用 Clojure 作为编程语言有多种方法。我们将了解两种使用 Clojure 编程的方法。

*   `Leiningen` - `Leiningen` 是创建、构建和自动化 Clojure 项目的重要工具。
*   `Eclipse 插件` - 有一个名为 `CounterClockwise` 的插件，可用于 `Eclipse` 在 `Eclipse IDE` 中进行 Clojure 开发。

## 莱宁根装置

在继续安装之前，请确保满足以下系统要求。

### 系统要求

| `JDK` | `JDK 1.7` 或更高版本 |
| 记忆 | 2 GB 内存（推荐） |

**步骤 1** - 下载二进制安装。转至链接[http://leiningen-wininstaller](http://leiningen-win-installer.djpowell.net/)获取 Windows Installer。单击该选项开始下载 `Groovy` 安装程序。

**步骤 2** - 启动安装程序并单击“下一步”按钮。

![启动安装程序](img/91a518ac846cbe66a4a6b442304367b1.png)

**步骤 3** - 指定安装位置，然后单击“下一步”按钮。

![地点安装](img/dd2c82ffd6bef54c41c650cd23753fea.png)

**步骤 4** - 安装程序将检测现有 `Java` 安装的位置。单击“下一步”按钮继续。

![Java安装](img/b4f0072066c3fcb048a345cd65526435.png)

**步骤 5** - 单击“安装”按钮开始安装。

![开始安装](img/980f8a5c340be8df7a2eb6138305214d.png)

安装完成后，您将可以选择打开 `Clojure REPL`，这是一个可用于创建和测试 `Clojure` 程序的环境。

![Clojure 程序](img/d136aa4a0f7c9540a4a09e024cc53852.png)

## Eclipse 安装

在继续安装之前，请确保满足以下系统要求。

### 系统要求

| `JDK` | `JDK 1.7` 或更高版本 |
| `蚀` | `日食 4.5（火星）` |

**步骤 1** - 打开 `Eclipse` 并单击菜单项。单击帮助 → `Eclipse Marketplace`。

![日食市场](img/d37a3a2b94b633d2ef7ff67c840e1839.png)

**步骤 2** - 在出现的对话框中输入关键字 `Clojure`，然后点击“Go”按钮。将出现逆时针选项，单击安装按钮开始安装此插件。

![Clojure 对话框](img/1dd08ec16cdf3490507a3c96ed7497f4.png)

**步骤 3** - 在下一个对话框中，单击“确认”按钮开始安装。

![Clojure 确认按钮](img/e9d12649a1deaedfebe9a4358a6b4a52.png)

**步骤 4** - 在下一个对话框中，系统将要求您接受许可协议。接受许可协议并单击完成按钮继续安装。

![接受许可协议](img/a0c5113034fe45f888613072b47f2fb5.png)

安装将开始，完成后，它将提示您重新启动 `Eclipse`。

重新启动 `Eclipse` 后，您将在 `Eclipse` 中看到创建新 `Clojure` 项目的选项。

![Clojure 项目](img/0e8ec3f56ad102ff1b93192cdada307e.png)