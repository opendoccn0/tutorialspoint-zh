# Behave - 重试机制

我们可以在 Behave 的功能文件中重新运行失败的场景。这是在格式化程序的帮助下完成的。

## 查看可用格式化程序

可以使用下面给出的命令查看 Behave 中所有可用的格式化程序：

```
behave –f help
```

使用命令后您可以看到以下屏幕：

![重试机制](img/dd8235755b6a4f4a0b8fc4c8928c89cb.png)

## 使用重新运行格式化程序

重新运行格式化程序用于捕获失败场景并将其输出到单独的文件中。让我们举个例子，其中有 1 个失败的功能。

![重新运行格式化程序](img/7f4eb2d685048c08320cb94fd9a8d5d6.png)

然后使用以下命令在另一个功能文件中捕获失败的功能：

```
behave –f rerun –o failed_features.feature
```

您可以看到以下内容：

![虚拟盒](img/70b0221414bb898cb497544a3989a139.png)

`failed_features.feature` 文件在项目内生成。它包含我们失败的功能文件名 `Payment1.feature`。

![带有命令的功能文件](img/2a1dfbdffc39fe99eb25580b35394649.png)

## 重新触发失败场景

要仅重新触发失败的场景，我们必须运行以下命令：

```
behave @failed_features.feature
```

您将看到以下屏幕：

![仅重新触发失败场景](img/d3fd4bd5f3d37db252f1290bdd467f42.png)