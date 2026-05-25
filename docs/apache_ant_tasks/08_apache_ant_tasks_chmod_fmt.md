# Apache Ant 任务 - Chmod

## 描述

`chmod` 任务在 Unix 上运行，其工作方式与 `chmod` 命令类似。它更改指定目录中的文件或所有文件的权限。

## 特性

| 编号 | 属性和描述 |
| :--- | :--- |
| 1 | `file` 必须更改权限的文件或单个目录。（强制的） |
| 2 | `dir` 保存必须更改权限的文件的目录。（强制的） |
| 3 | `perm` 新的权限。（强制的） |
| 4 | `includes` 必须包含的文件模式的逗号或空格分隔列表。（可选的） |
| 5 | `excludes` 必须排除的文件模式的逗号或空格分隔列表。（可选的） |
| 6 | `defaultexcludes` 指示是否应使用默认排除（`yes|no`）。（可选的）。默认为 `yes`。 |
| 7 | `parallel` 使用单个 `chmod` 命令处理所有指定的文件。（可选的）。默认为 `true`。 |
| 8 | `type` `file`、`dir` 之一或两者。如果设置为 `file`，则仅更改普通文件的权限。如果设置为 `dir`，则仅考虑目录。（可选的）。默认为 `file`。 |
| 9 | `maxparallel` 通过一次最多传递这么多源文件来限制并行度。将其设置为负整数表示无限制。（可选的）。默认为无限。 |
| 10 | `verbose` 执行后是否打印摘要。（可选的）。默认为 `false`。 |
| 11 | `os` 可以执行命令的操作系统列表。（可选的） |
| 12 | `osfamily` 使用的操作系统系列。（可选）。默认为 `Unix`。 |

## 例子

### 用法

使用以下内容创建 `build.xml` 文件：

```xml
<?xml version="1.0"?>
<project name="TutorialPoint" default="info">
   <target name="info">
      <chmod file="start.sh" perm="ugo+rx"/>
   </target>
</project>
```

上面的脚本使 `start.sh` 在 Unix 机器上可读且可执行。