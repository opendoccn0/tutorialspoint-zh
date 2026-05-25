# Apache Ant 任务 - EAR

## 描述

`Ear` 任务是 `Jar` 任务的扩展，对最终应存放在企业应用程序存档中的文件进行特殊处理。

## 特性

| 编号 | 属性和描述 |
| :--- | :--- |
| 1 | `destfile` 要创建的 EAR 文件。 |
| 2 | `appxml` 要使用的部署描述符 (`META-INF/application.xml`)。 |
| 3 | `basedir` 从中打包文件的目录。 |
| 4 | `compress` 不仅存储数据而且压缩它们。除非您将 `preservecompress` 属性设置为 `false`，否则这将适用于整个存档，而不仅仅是您在更新时添加的文件。 |
| 5 | `preservecompress` 对于来自现有存档的条目（例如嵌套的 `zipfileset` 或更新存档时），请保持原来的压缩状态，而不是使用 `compress` 属性。 |
| 6 | `encoding` 用于存档内文件名的字符编码。 |
| 7 | `filesonly` 仅存储文件条目。 |
| 8 | `includes` 必须包含的文件模式的逗号或空格分隔列表。 |
| 9 | `includesfile` 文件名。该文件的每一行都被视为一个包含模式。 |
| 10 | `excludes` 必须排除的文件模式的逗号或空格分隔列表。 |
| 11 | `excludesfile` 文件名。该文件的每一行都被视为排除模式。 |
| 12 | `defaultexcludes` 指示是否应使用默认排除（`yes`|`no`）。 |
| 13 | `manifest` 要使用的清单文件。 |
| 14 | `filesetmanifest` 在 `zipfileset` 或 `zipgroupfileset` 文件中找到清单文件时的行为。有效值为 `skip`、`merge` 和 `mergewithoutmain`。`merge` 会将所有清单合并在一起，并将其合并到任何其他指定的清单中。`mergewithoutmain` 合并清单中除 `Main` 部分之外的所有内容。 |
| 15 | `whenmanifestmissing` 没有文件匹配时的行为。有效值为 `fail`、`skip` 和 `create`。 |
| 16 | `manifestencoding` 当指定清单文件时，用于读取 JAR 清单的编码。 |
| 17 | `index` 是否创建索引列表以加速类加载。除非您使用嵌套的 `indexjars` 元素指定其他 jar，否则只有该 jar 的内容才会包含在索引中。 |
| 18 | `indexmetaInf` 是否在索引中包含 `META-INF` 及其子项。如果 `index` 为 `false`，则没有任何影响。Oracle 的 jar 实现过去常常跳过 `META-INF` 目录，而 Ant 也遵循了该示例。Java 5 中的行为已更改。为了避免在 Java 1.4 或更早版本上 Ant 生成的 jar 出现问题，除非明确要求，否则 Ant 将不会包含 `META-INF`。 |
| 19 | `manifestencoding` 当指定清单文件时，用于读取 JAR 清单的编码。 |
| 20 | `update` 指示是否更新或覆盖目标文件（如果已存在）。 |
| 21 | `duplicate` 发现重复文件时的行为。有效值为 `add`、`preserve` 和 `fail`。 |
| 22 | `roundup` 文件修改时间是否将四舍五入到下一个偶数秒。 |
| 23 | `level` 应执行文件压缩的非默认级别。有效值范围从 `0`（无压缩/最快）到 `9`（最大压缩/最慢）。 |
| 24 | `preserve0permissions` 当更新存档或添加来自不同存档的条目时，Ant 将假定 Unix 权限值为 `0`（不允许任何人对文件/目录执行任何操作）意味着根本没有存储权限，而不是真正的权限，并且将会应用它自己的默认值。 |
| 25 | `uselanguageencodingflag` 如果编码为 `UTF-8`，是否设置语言编码标志。如果编码不是 `UTF-8`，则此设置不会产生任何影响。 |
| 26 | `createunicodeextrafield` 是否创建 Unicode 额外字段以在条目的元数据中再次存储文件名。 |
| 27 | `fallbacktoUTF8` 如果文件名无法使用指定的编码进行编码，是否使用 `UTF-8` 和语言编码标志来代替指定的编码。 |
| 28 | `mergeclasspathattributes` 是否合并在不同清单中找到的类路径属性（如果合并清单）。如果为 `false`，则仅保留最后合并的清单的属性。 |
| 29 | `flattenattributes` 是否将在一个部分中多次出现的属性（这只可能发生在类路径属性中）合并到单个属性中。 |
| 30 | `zip64mode` 何时对条目使用 Zip64 扩展名。可能的值 `never`、`always` 和 `as-needed`。 |

## 例子

### 用法

使用以下内容创建 `build.xml` -

```xml
<?xml version="1.0"?>
<project name="TutorialPoint" default="info">
   <property name="src.dir" value="src" />
   <property name="build.dir" value="build" />
   <target name="info">
      <ear destfile="${build.dir}/myapp.ear" appxml="${src.dir}/metadata/application.xml">
         <fileset dir="${build.dir}" includes="*.jar,*.war"/>
      </ear>
   </target>
</project>
```

上面的脚本将在当前目录中创建一个 ear 文件作为 `myapp.ear`。

### 输出

在上面的构建文件上运行 Ant 会产生以下输出 -

```shell
F:\tutorialspoint\ant>ant
Buildfile: F:\tutorialspoint\ant\build.xml

info:
   [ear] Building ear: F:\tutorialspoint\ant\build\myapp.ear

BUILD SUCCESSFUL
Total time: 1 second
```