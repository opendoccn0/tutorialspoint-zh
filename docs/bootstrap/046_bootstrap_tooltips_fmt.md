# Bootstrap - 工具提示

本章将讨论添加自定义 Bootstrap 工具提示。工具提示通常显示为一个小的浮动框，当用户将鼠标悬停在或单击特定 UI 元素（例如按钮、图标或超链接）时，该浮动框就会出现。

工具提示用于为可能需要有关 UI 元素的用途或功能的更多信息的用户提供上下文、解释或说明。

> 使用工具提示插件时要记住的事项：
> *   由于工具提示依赖于第三方库 [Popper](https://popper.js.org/) 进行定位，因此您必须在 `bootstrap.js` 之前包含 `popper.min.js` 或使用 `bootstrap.bundle.min.js` / `bootstrap.bundle.js`（其中包含 Popper）才能使工具提示正常工作。
> *   您必须首先初始化工具提示，因为出于性能原因选择加入工具提示。
> *   零长度 `title` 值永远不会显示工具提示。
> *   触发工具提示不适用于隐藏元素。
> *   `.disabled` 或禁用元素的工具提示必须使用包装元素触发。
> *   为了避免工具提示居中，请使用 `white-space: nowrap;` 在 `<a>` 元素上。
> *   在从 DOM 中删除任何元素之前，必须隐藏与它们对应的工具提示。
> *   在 Shadow DOM 中，可以通过元素触发工具提示。

## 启用工具提示

通过 `data-bs-toggle` 属性初始化页面上的所有工具提示。

```
const tooltipTriggerList = document.querySelectorAll('[data-bs-toggle="tooltip"]')
const tooltipList = [...tooltipTriggerList].map(tooltipTriggerEl => new bootstrap.Tooltip(tooltipTriggerEl))
```

## 创建工具提示

将 `data-bs-toggle="tooltip"` 属性添加到元素，以创建工具提示。

*   `data-bs-toggle` 属性定义工具提示。
*   `title` 属性定义要在工具提示内显示的文本。

[examples/bootstrap_tooltip_creation.php](examples/bootstrap_tooltip_creation.php)

### 例子

您可以使用“编辑并运行”选项编辑并尝试运行此代码。

```
<!DOCTYPE html>
<html lang="en">
  <head>
    <title>Bootstrap Tooltips</title>
    <meta charset="UTF-8">
    <meta http-equiv="X-UA-Compatible" content="IE=edge">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.2.3/dist/css/bootstrap.min.css" rel="stylesheet">
    <script src="https://cdn.jsdelivr.net/npm/bootstrap@5.2.3/dist/js/bootstrap.bundle.min.js"></script>
  </head>
  <body>
      <h4>Bootstrap tooltip creation</h4>
      <button type="button" class="btn btn-lg btn-success" data-bs-toggle="tooltip" title="Tooltip description" data-content="Tooltip desc">View tooltip</button>

      <script>
        const tooltipTriggerList = document.querySelectorAll('[data-bs-toggle="tooltip"]')
        const tooltipList = [...tooltipTriggerList].map(tooltipTriggerEl => new bootstrap.Tooltip(tooltipTriggerEl))
      </script>
  </body>
</html>
```

## 链接上的工具提示

也可以使用属性 `data-bs-toggle` 将工具提示添加到链接中。让我们看一个例子：

[examples/bootstrap_tooltip_link.php](examples/bootstrap_tooltip_link.php)

### 例子

您可以使用“编辑并运行”选项编辑并尝试运行此代码。

```
<!DOCTYPE html>
<html lang="en">
  <head>
    <title>Bootstrap Tooltip</title>
    <meta charset="UTF-8">
    <meta http-equiv="X-UA-Compatible" content="IE=edge">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.2.3/dist/css/bootstrap.min.css" rel="stylesheet">
    <script src="https://cdn.jsdelivr.net/npm/bootstrap@5.2.3/dist/js/bootstrap.bundle.min.js"></script>
  </head>
  <body>
    <h4>Tooltip on link</h4>
    <p class="muted">The  <a href="#" data-bs-toggle="tooltip" data-bs-title="Sample Tooltip">tooltip</a> is used for displaying some extra information about any content. This can be added to a <a href="#" data-bs-toggle="tooltip" data-bs-title="Second tooltip">link</a>.</p>
    <script>
      const tooltipTriggerList = document.querySelectorAll('[data-bs-toggle="tooltip"]')
      const tooltipList = [...tooltipTriggerList].map(tooltipTriggerEl => new bootstrap.Tooltip(tooltipTriggerEl))
    </script>
  </body>
</html>
```

> 请随意在 HTML 中使用 `title` 或 `data-bs-title`。当使用 `title` 时，当元素被渲染时，`Popper` 会自动用 `data-bs-title` 替换它。

## 自定义工具提示

Bootstrap 提供了一个自定义类 `data-bs-custom-class="custom-tooltip"` 来自定义工具提示。让我们看一个例子：

[examples/bootstrap_custom_tooltip.php](examples/bootstrap_custom_tooltip.php)

### 例子

您可以使用“编辑并运行”选项编辑并尝试运行此代码。

```
<!DOCTYPE html>
<html lang="en">
  <head>
    <title>Bootstrap Tooltip</title>
    <meta charset="UTF-8">
    <meta http-equiv="X-UA-Compatible" content="IE=edge">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.2.3/dist/css/bootstrap.min.css" rel="stylesheet">
    <script src="https://cdn.jsdelivr.net/npm/bootstrap@5.2.3/dist/js/bootstrap.bundle.min.js"></script>
  </head>
  <body>
    <h4>Custom Tooltip</h4>
    <button type="button" class="btn btn-primary"
          data-bs-toggle="tooltip" data-bs-placement="right"
          data-bs-custom-class="custom-tooltip"
          data-bs-title="Tooltip is created as custom tooltip.">
          Custom tooltip
  </button>
    <script>
      const tooltipTriggerList = document.querySelectorAll('[data-bs-toggle="tooltip"]')
      const tooltipList = [...tooltipTriggerList].map(tooltipTriggerEl => new bootstrap.Tooltip(tooltipTriggerEl))
    </script>
  </body>
</html>
```

## 工具提示的定位

工具提示的定位有四个选项：左对齐、右对齐、顶部对齐和底部对齐。

默认情况下，工具提示将显示在元素顶部。

`data-bs-placement` 属性用于设置工具提示的位置。

[examples/bootstrap_tooltip_position.php](examples/bootstrap_tooltip_position.php)

### 例子

您可以使用“编辑并运行”选项编辑并尝试运行此代码。

```
<!DOCTYPE html>
<html lang="en">
  <head>
    <title>Bootstrap - Tooltip</title>
    <meta charset="UTF-8">
    <meta http-equiv="X-UA-Compatible" content="IE=edge">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0-alpha3/dist/css/bootstrap.min.css" rel="stylesheet">
    <link href="https://getbootstrap.com/docs/5.3/assets/css/docs.css" rel="stylesheet">
    <script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0-alpha3/dist/js/bootstrap.bundle.min.js"></script>
  </head>
  <body class="p-3 m-0 border-0 bd-example tooltip-demo">
    <h4>Tooltip example - Position</h4>
    <button type="button"   class="btn btn-secondary" data-bs-toggle="tooltip" data-bs-placement="top"    data-bs-title="Top Tooltip">
    Top Tooltip
    </button>
    <button type="button" class="btn btn-secondary" data-bs-toggle="tooltip" data-bs-placement="right"  data-bs-title="Right Tooltip">
    Right Tooltip
    </button>
    <button type="button" class="btn btn-secondary" data-bs-toggle="tooltip" data-bs-placement="bottom" data-bs-title="Bottom Tooltip">
    Bottom Tooltip
    </button>
    <button type="button" class="btn btn-secondary" data-bs-toggle="tooltip" data-bs-placement="left"   data-bs-title="Left Tooltip">
    Left Tooltip
    </button>
    <script>
      const tooltipTriggerList = document.querySelectorAll('[data-bs-toggle="tooltip"]')
      const tooltipList = [...tooltipTriggerList].map(tooltipTriggerEl => new bootstrap.Tooltip(tooltipTriggerEl))
    </script>
  </body>
</html>
```

## 带有自定义 HTML 的工具提示

下面给出的示例显示了添加了自定义 HTML 的工具提示。

[examples/bootstrap_tooltip_html.php](examples/bootstrap_tooltip_html.php)

### 例子

您可以使用“编辑并运行”选项编辑并尝试运行此代码。

```
<!DOCTYPE html>
<html lang="en">
  <head>
    <title>Bootstrap Tooltips</title>
    <meta charset="UTF-8">
    <meta http-equiv="X-UA-Compatible" content="IE=edge">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.2.3/dist/css/bootstrap.min.css" rel="stylesheet">
    <script src="https://cdn.jsdelivr.net/npm/bootstrap@5.2.3/dist/js/bootstrap.bundle.min.js"></script>
  </head>
  <body>
    <h4>Bootstrap tooltip creation with HTML</h4>

    <button type="button" class="btn btn-secondary" data-bs-toggle="tooltip" data-bs-html="true" title="<em>Tooltip</em> <u>with</u> <b>HTML</b>">
      Tooltip with HTML
    </button>
    <script>
      const tooltipTriggerList = document.querySelectorAll('[data-bs-toggle="tooltip"]')
      const tooltipList = [...tooltipTriggerList].map(tooltipTriggerEl => new bootstrap.Tooltip(tooltipTriggerEl))
    </script>
  </body>
</html>
```

## 标记

对于任何 HTML 元素上的工具提示，工具提示所需的标记只是`data`属性和`title`。

生成的工具提示的标记很简单，并且默认设置为顶部。

[examples/bootstrap_tooltip_markup.php](examples/bootstrap_tooltip_markup.php)

### 例子

您可以使用“编辑并运行”选项编辑并尝试运行此代码。

```
<!DOCTYPE html>
<html lang="en">
  <head>
    <title>Bootstrap Tooltips</title>
    <meta charset="UTF-8">
    <meta http-equiv="X-UA-Compatible" content="IE=edge">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.2.3/dist/css/bootstrap.min.css" rel="stylesheet">
    <script src="https://cdn.jsdelivr.net/npm/bootstrap@5.2.3/dist/js/bootstrap.bundle.min.js"></script>
  </head>
  <body>
    <h4>Bootstrap tooltip markup</h4>

    <!-- HTML to write -->
    <a href="#" data-bs-toggle="tooltip" title="Markup for a tooltip!">Hover over me for markup</a>
    <!-- Generated markup by the plugin -->
    <div class="tooltip bs-tooltip-top" role="tooltip">
    <div class="tooltip-arrow"></div>
    <div class="tooltip-inner">
        Markup for a tooltip
    </div>
    </div>
    <script>
      const tooltipTriggerList = document.querySelectorAll('[data-bs-toggle="tooltip"]')
      const tooltipList = [...tooltipTriggerList].map(tooltipTriggerEl => new bootstrap.Tooltip(tooltipTriggerEl))
    </script>
  </body>
</html>
```

## 禁用元素上的工具提示

用户无法聚焦、悬停或单击具有`disabled`属性的元素来触发工具提示。因此，为了触发工具提示，请使用包装器`<div>`或`<span>`。

使用`tabindex="0"`使其可通过键盘获得焦点。

[examples/bootstrap_tooltip_disabled.php](examples/bootstrap_tooltip_disabled.php)

### 例子

以下是禁用元素上的工具提示示例：

您可以使用“编辑并运行”选项编辑并尝试运行此代码。

```
<!DOCTYPE html>
<html lang="en">
  <head>
    <title>Bootstrap Tooltips</title>
    <meta charset="UTF-8">
    <meta http-equiv="X-UA-Compatible" content="IE=edge">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.2.3/dist/css/bootstrap.min.css" rel="stylesheet">
    <script src="https://cdn.jsdelivr.net/npm/bootstrap@5.2.3/dist/js/bootstrap.bundle.min.js"></script>
  </head>
  <body>
    <h4>Tooltip on Disabled Element</h4>
    <span class="d-inline-block" tabindex="0" data-bs-toggle="tooltip" title="Tooltip Disabled">
      <button class="btn btn-secondary" type="button" disabled>Button Disabled</button>
    </span>
    <script>
      const tooltipTriggerList = document.querySelectorAll('[data-bs-toggle="tooltip"]')
      const tooltipList = [...tooltipTriggerList].map(tooltipTriggerEl => new bootstrap.Tooltip(tooltipTriggerEl))
    </script>
  </body>
</html>
```

## 选项

*   选项名称可以附加到类`data-bs-`并且该选项可以作为属性传递，例如`data-bs-boundary="{value}"`。
*   通过数据属性传递选项时，请确保将大小写类型从`"camelCase"`更改为`"kebab-case"`，例如使用`data-bs-fallback-placements="[array]"`而不是`data-bs-fallbackPlacements= “[数组]”`。

[examples/bootstrap_tooltip_options.php](examples/bootstrap_tooltip_options.php)

### 例子

以下是作为属性添加到`.data-bs-` class的选项示例：

您可以使用“编辑并运行”选项编辑并尝试运行此代码。

```
<!DOCTYPE html>
<html lang="en">
  <head>
    <title>Bootstrap Tooltips - Options</title>
    <meta charset="UTF-8">
    <meta http-equiv="X-UA-Compatible" content="IE=edge">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.2.3/dist/css/bootstrap.min.css" rel="stylesheet">
    <script src="https://cdn.jsdelivr.net/npm/bootstrap@5.2.3/dist/js/bootstrap.bundle.min.js"></script>
  </head>
  <body>
    <h4>Tooltip options</h4>
    <button type="button" class="btn btn-lg btn-success" data-bs-toggle="tooltip"  data-bs-title ="Title added through options and that overrides the title provided" title="Tooltip description" data-content="Tooltip desc">View tooltip</button>

    <script>
      const tooltipTriggerList = document.querySelectorAll('[data-bs-toggle="tooltip"]')
      const tooltipList = [...tooltipTriggerList].map(tooltipTriggerEl => new bootstrap.Tooltip(tooltipTriggerEl))
    </script>
  </body>
</html>
```

下表显示了 Bootstrap 提供的各种选项，这些选项将作为数据属性附加到`.data-bs-`类中。

| 姓名 | 类型 | 默认 | 描述 |
| --- | --- | --- | --- |
| `allowlist` | 目的 | [默认值](https://getbootstrap.com/docs/5.3/getting-started/javascript/#sanitizer) | 包含允许的属性和标签的对象。 |
| `animation` | 布尔值 | `true` | CSS 淡入淡出过渡应用于工具提示。 |
| `boundary` | 字符串、元素 | `'clippingParents'` | 默认情况下，它是“clippingParents”并且可以接受 HTML 元素引用（仅通过 JavaScript）。 |
| `container` | 字符串、元素、假 | `false` | 将工具提示附加到特定元素。 |
| `customClass` | 字符串、函数 | `''` | 除了模板中指定的任何类之外，还将添加这些类。要添加多个类，请用空格分隔它们：“class-1 class-2”。 |
| `delay` | 数量、物体 | `0` | 延迟显示和隐藏工具提示（毫秒）。对象结构为：`delay: { "show": 500, "hide": 100 }`。 |
| `fallbackPlacements` | 大批 | `['top', 'right', 'bottom', 'left']` | 通过提供数组中的展示位置列表来定义后备展示位置。 |
| `html` | 布尔值 | `false` | 允许在工具提示中使用 HTML。 |
| `offset` | 数组、字符串、函数 | `[0, 0]` | 工具提示相对于其目标的偏移。例如：`data-bs-offset="10,20"`。 |
| `placement` | 字符串、函数 | `'top'` | 决定工具提示的位置。 |
| `popperConfig` | null、对象、函数 | `null` | 更改 Bootstrap 的默认 Popper 配置。 |
| `sanitize` | 布尔值 | `true` | 启用或禁用清理。 |
| `sanitizeFn` | 空，函数 | `null` | 您可以提供自己的清理功能。 |
| `selector` | 字符串，假 | `false` | 使用选择器，工具提示对象将被委托给指定的目标。 |
| `template` | 细绳 | `''` | 创建工具提示时，请使用基本 HTML。 |
| `title` | 字符串、元素、函数 | `''` | 它指的是工具提示的标题。 |
| `trigger` | 细绳 | `'hover focus'` | 显示工具提示的触发方式：单击、悬停、聚焦、手动。 |