# Struts 2 - 主题和模板

在开始本章的实际教程之前，让我们看一下[https://struts.apache.org](https://struts.apache.org)给出的一些定义：

| 编号 | 术语和描述 |
| :--- | :--- |
| 1 | **标签**：从 JSP、FreeMarker 或 Velocity 中执行的一小段代码。 |
| 2 | **模板**：一段代码，通常用 FreeMarker 编写，可以通过某些标签（HTML 标签）呈现。 |
| 3 | **主题**：打包在一起以提供通用功能的模板集合。 |

我还建议阅读[Struts 2 本地化](/struts_2/struts_localization.htm)章节，因为我们将再次使用相同的示例来进行练习。

当您在网页中使用 Struts 2 标记（例如 `<s:submit>`、`<s:textfield>` 等）时，Struts 2 框架会生成具有预配置样式和布局的 HTML 代码。Struts 2 带有三个内置主题：

| 编号 | 主题和描述 |
| :--- | :--- |
| 1 | **简单主题**：一个没有“花哨”的最小主题。例如，文本字段标记呈现 HTML `<input/>` 标记，而无需标签、验证、错误报告或任何其他格式或功能。 |
| 2 | **XHTML主题**：这是 Struts 2 使用的默认主题，提供了简单主题提供的所有基础知识，并添加了一些功能，例如 HTML 的标准两列表布局、每个 HTML 的标签、验证和错误报告等。 |
| 3 | **CSS_XHTML 主题**：该主题提供了简单主题提供的所有基础知识，并添加了一些功能，例如基于 CSS 的标准两列布局，使用 `<div>` 作为 HTML Struts 标签，为每个 HTML Struts 标签使用标签，根据 CSS 样式表放置。 |

如上所述，如果不指定主题，那么 Struts 2 将默认使用 `xhtml` 主题。例如，这个 Struts 2 选择标签：

```xml
<s:textfield name = "name" label = "Name" />
```

生成以下 HTML 标记：

```html
<tr>
   <td class="tdLabel">
      <label for = "empinfo_name" class="label">Name:</label>
   </td>
   <td>
      <input type = "text" name = "name" value = "" id = "empinfo_name"/>
   </td>
</tr>
```

这里的 `empinfo` 是 `struts.xml` 文件中定义的 action 名称。

## 选择主题

您可以根据 Struts 2、标签指定主题，也可以使用以下方法之一来指定 Struts 2 应使用的主题：

*   特定标签上的 `theme` 属性
*   标签周围的表单标签上的 `theme` 属性
*   名为 `theme` 的页面范围属性
*   名为 `theme` 的请求范围属性
*   名为 `theme` 的会话范围属性
*   名为 `theme` 的应用程序范围属性
*   `struts.properties` 中的 `struts.ui.theme` 属性（默认为 `xhtml`）

如果您愿意为不同的标签使用不同的主题，以下是在标签级别指定它们的语法：

```xml
<s:textfield name = "name" label = "Name" theme="xhtml"/>
```

因为基于每个标签使用主题不太实用，所以我们可以使用以下标签在 `struts.properties` 文件中指定规则：

```properties
# Standard UI theme
struts.ui.theme = xhtml
# Directory where theme template resides
struts.ui.templateDir = template
# Sets the default template type. Either ftl, vm, or jsp
struts.ui.templateSuffix = ftl
```

以下是我们从本地化章节中获得的结果，其中我们使用了默认主题，并在 `struts-default.properties` 文件中设置了 `struts.ui.theme = xhtml`，该文件默认位于 `struts2-core.xy.z.jar` 文件中。

![英文输出](img/8d735e73c5c807f81f7aa57905608c0d.png)

## 主题如何运作？

对于给定的主题，每个 struts 标签都有一个关联的模板，例如 `<s:textfield>` → `text.ftl` 和 `<s:password>` → `password.ftl` 等。

这些模板文件压缩在 `struts2-core.xy.z.jar` 文件中。这些模板文件为每个标签保留预定义的 HTML 布局。

通过这种方式，Struts 2 框架使用 Struts 标签和关联模板生成最终的 HTML 标记代码。

```
Struts 2 tags + Associated template file = Final HTML markup code.
```

默认模板是用 FreeMarker 编写的，并且具有扩展名 `.ftl`。

您还可以使用 velocity 或 JSP 设计模板，并使用 `struts.ui.templateSuffix` 和 `struts.ui.templateDir` 在 `struts.properties` 中相应地设置配置。

## 创建新主题

创建新主题的最简单方法是复制任何现有主题/模板文件并进行所需的修改。

让我们首先在 `WebContent/WEB-INF/classes` 中创建一个名为 `template` 的文件夹以及一个名为新主题名称的子文件夹。例如，`WebContent/WEB-INF/classes/template/mytheme`。

从这里，您可以从头开始构建模板，也可以从 Struts2 发行版复制模板，以便将来根据需要进行修改。

我们将出于学习目的修改现有的默认模板 `xhtml`。现在，让我们将 `struts2-core-xyz.jar/template/xhtml` 中的内容复制到主题目录中，并仅修改 `WebContent/WEB-INF/classes/template/mytheme/control.ftl` 文件。当我们打开 `control.ftl` 时，其中将包含以下几行：

```ftl
<table class="${parameters.cssClass?default('wwFormTable')?html}"<#rt/>
<#if parameters.cssStyle??> style="${parameters.cssStyle?html}"<#rt/>
</#if>
>
```

让我们将上面的文件 `control.ftl` 更改为具有以下内容：

```ftl
<table style = "border:1px solid black;">
```

如果您检查 `form.ftl`，那么您会发现该文件中使用了 `control.ftl`，但 `form.ftl` 是从 `xhtml` 主题引用该文件。因此，让我们将其更改如下：

```ftl
<#include "/${parameters.templateDir}/xhtml/form-validate.ftl" />
<#include "/${parameters.templateDir}/simple/form-common.ftl" />
<#if (parameters.validate?default(false))>
   onreset = "${parameters.onreset?default('clearErrorMessages(this);\
   clearErrorLabels(this);')}"

<#else>
   <#if parameters.onreset??>
      onreset="${parameters.onreset?html}"
   </#if>
</#if>
#include "/${parameters.templateDir}/mytheme/control.ftl" />
```

我假设您对 FreeMarker 模板语言不太了解，但您仍然可以通过查看 `.ftl` 文件来很好地了解要做什么。

但是，让我们保存上述更改，然后返回本地化示例并创建包含以下内容的 `WebContent/WEB-INF/classes/struts.properties` 文件：

```properties
# Customized them
struts.ui.theme = mytheme
# Directory where theme template resides
struts.ui.templateDir = template
# Sets the template type to ftl.
struts.ui.templateSuffix = ftl
```

现在，完成此更改后，右键单击项目名称，然后单击“导出”>“WAR 文件”以创建一个 War 文件。然后将此 WAR 部署到 Tomcat 的 `webapps` 目录中。最后，启动 Tomcat 服务器并尝试访问 URL `http://localhost:8080/HelloWorldStruts2`。这将产生以下屏幕：

![主题和模板](img/6fbb30097a1441458ff0c6b8317b4dcf.png)

您可以看到表单组件周围有一个边框，这是我们从 `xhtml` 主题复制后对主题进行更改的结果。如果您花很少的精力学习 FreeMarker，那么您将能够非常轻松地创建或修改您的主题。

我希望您现在对 Struts 2 主题和模板有了基本的了解，不是吗？