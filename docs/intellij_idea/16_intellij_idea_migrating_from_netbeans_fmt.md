# Intellij Idea - 从 NetBeans 迁移

NetBeans 是另一个流行的 Java IDE。如果您是 NetBeans 的当前用户并希望从 NetBeans 迁移到 IntelliJ，那么这将是一个很好的起点。

本章讨论在 IntelliJ 中导入 NetBeans 项目、其与 NetBeans 等效的术语、流行的快捷方式和常见问题。

## 导入 NetBeans 项目

在本节中，我们将学习如何导入 NetBeans 项目。按照以下步骤导入项目 -

*   导航至`文件`→`新建`→`现有来源的项目`
*   选择您的 NetBeans 项目目录。
*   当导入项目向导打开时，选择`从现有源创建项目`选项。
*   按照屏幕上的说明继续。

## IntelliJ 与 NetBeans 术语

下表比较了 IntelliJ 和 NetBeans 术语 -

| 智能 | 网豆 |
| --- | --- |
| 模块 | 项目 |
| 全球图书馆 | 全球图书馆 |
| 模块库 | 项目库 |
| 模块依赖 | 项目依赖 |
| 模块SDK | 项目特定的SDK |

## 流行的快捷方式

IntelliJ 是一个以键盘为中心的 IDE。它提供了大多数操作的快捷方式。下表列出了一些重要的快捷键 -

| 行动 | 捷径 |
| --- | --- |
| 运行Java程序 | `Ctrl+Shift+F10` |
| 组织进口 | `Ctrl+Alt+O` |
| `System.out.println()` | 输入 `sout` 并按 `ctrl+j` |
| 删除当前行 | `Ctrl + y` |
| 搜索 | `Ctrl + Shift + F` |
| 生成 getter 和 setter | `alt + 插入` |
| 格式代码 | `Ctrl+Alt+l` |
| 注释掉代码 | `Ctrl + /` |
| 前往线路 | `Ctrl + g` |
| 前往声明 | `Ctrl + B` |
| 改名 | `Shift+F6` |
| 移动线 | `Ctrl + Shift + 上/下` |

## 调试器快捷键

下表列出了一些重要的调试器快捷方式 -

| 调试动作 | 捷径 |
| --- | --- |
| 调试程序 | `Shift + F9` |
| 选择配置并调试 | `Shift+Alt+F9` |
| 跨过去 | `F8` |
| 步入 | `F7` |
| 智能步入 | `Shift + F7` |
| 走出去 | `Shift + F8` |
| 用力跨过 | `Shift+Alt+F8` |
| 强行步入 | `Shift+Alt+F7` |
| 恢复程序 | `F9` |
| 评估表达 | `Alt+F8` |
| 切换断点 | `Ctrl+F8` |
| 查看断点 | `Ctrl+Shift+F8` |

## 常见问题解答和提示

在本节中，我们将介绍一些常见问题解答和提示。常见问题解答和提示如下 -

### 我可以在 IntelliJ IDEA 中使用 NetBeans 键绑定吗？

*   导航到`文件` → `设置`并选择`键盘映射`。
*   从下拉框中选择`NetBeans`

![下拉框](img/ed18b2f4453d123406e7ab4769d93e70.png)

### IntelliJ IDEA 中的本地历史记录与 NetBeans 中的本地历史记录不同吗？

一般来说，IntelliJ IDEA 中的本地历史记录更加详细。无论您对目录、文件、类、方法或字段或代码块执行什么操作，都会反映在您的本地历史记录中。本地历史记录还包括 VCS 操作。

### 我可以在 IntelliJ IDEA 中启用“保存时编译”吗？

*   导航到`文件` → `设置` → `构建、执行、部署` → `编译器`
*   选择`自动构建项目`选项。
*   单击“确定”按钮。

![自动构建项目](img/3669f69f0d8347ad8d3f0c9eea6a06c5.png)

### 我可以在 IntelliJ IDEA 中使用 NetBeans 插件吗？

你不能。

### 是否可以使用 IntelliJ IDEA 构建 NetBeans RCP 应用程序？

有可能的; 但是，您将无法获得与使用 NetBeans 相同的支持（向导、菜单操作等）。欲了解更多详情，请访问 [此。](https://dzone.com/articles/using-intellij-idea-netbeans)