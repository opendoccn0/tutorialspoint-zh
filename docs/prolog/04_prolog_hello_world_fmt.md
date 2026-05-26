# Prolog - 你好世界

在上一节中，我们已经了解了如何安装 `GNU Prolog`。现在，我们将了解如何在 `Prolog` 环境中编写一个简单的 **Hello World程序。**

## 你好世界计划

运行 `GNU prolog` 后，我们可以直接从控制台编写 `hello world` 程序。为此，我们必须编写如下命令 -
```
write('Hello World').
```
**注意**- 在每一行之后，您必须使用一个句点 (`.`) 符号来表明该行已结束。

相应的输出如下所示 -

![你好世界](img/232fe9f673bec2502bf3d1284a2bd31a.png)

现在让我们看看如何在 `Prolog` 控制台中运行 `Prolog` 脚本文件（扩展名为 `*.pl`）。

在运行 `*.pl` 文件之前，我们必须将该文件存储到 `GNU prolog` 控制台指向的目录中，否则只需通过以下步骤更改目录 -

**步骤 1** - 从 `prolog` 控制台，转到 `文件 > 更改目录`，然后单击该菜单。

**步骤 2** - 选择正确的文件夹并按 **OK**。

![选择工作目录](img/640b4f3fb0fe587403cb385f0940a809.png)

现在我们可以在 `prolog` 控制台中看到，它表明我们已经成功更改了目录。

![序言_控制台](img/826d821f84b66ca0795739ed2905f500.png)

**步骤 3** - 现在创建一个文件（扩展名为 `*.pl`）并编写代码如下 -
```
main :- write('This is sample Prolog program'),
write(' This program is written into hello_world.pl file').
```
现在让我们运行代码。要运行它，我们必须按如下方式编写文件名 -
```
[hello_world]
```
输出如下 -

![序言控制台1](img/ace870424ecd7d67c9b4eb4102803f07.png)