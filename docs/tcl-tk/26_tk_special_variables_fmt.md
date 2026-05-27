# Tk - 特殊变量

在 Tk 中，我们将一些变量分类为特殊变量，它们具有预定义的用法/功能。下面列出了特殊变量的列表。

| 序号 | 特殊变量和描述 |
| :--- | :--- |
| 1 | `tk_library` 用于设置标准 Tk 库的位置。 |
| 2 | `tk_patchLevel` 指 Tk 解释器的当前补丁级别。 |
| 3 | `tk_strictMotif` 当非零时，Tk 尝试尽可能严格地遵循 Motif 的外观和感觉。 |
| 4 | `tk_version` 显示 Tk 版本。 |

上述特殊变量对于 Tk 解释器有其特殊含义。

## 使用 Tk 特殊变量的示例

让我们看一下特殊变量的示例。

### tk_version

```
#!/usr/bin/wish

puts $tk_version
```

当您运行该程序时，您将得到类似的输出，如下所示。

```
8.5
```

### tk_library

```
#!/usr/bin/wish

puts $tk_library
```

当您运行该程序时，您将得到类似的输出，如下所示。

```
/Library/Frameworks/Tk.framework/Versions/8.6/Resources/Scripts
```

### tk_patchLevel

```
#!/usr/bin/wish

puts $tk_patchLevel
```

当您运行该程序时，您将得到类似的输出，如下所示。

```
8.6.1
```

### tk_strictMotif

```
#!/usr/bin/wish

puts $tk_strictMotif
```

当您运行该程序时，您将得到类似的输出，如下所示。

```
0
```