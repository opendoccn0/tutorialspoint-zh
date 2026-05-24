# 基础 - Sass

* * *

SASS 有助于使 Foundation 中的代码更加灵活和可定制。

## 兼容性

要安装基于 SASS 的 Foundation 版本，应在 Windows 上安装 Ruby。Foundation 可以使用 Ruby SASS 和 libsass 进行编译。我们推荐使用**node-sass 3.4.2+**版本来编译SASS。

### 需要自动前缀

Autoprefixer 处理 SASS 文件。*gulp-autoprefixer*用于构建该过程。以下自动前缀设置用于获得正确的浏览器支持。

```
autoprefixer ({
   browsers: ['last 2 versions', 'ie >= 9', 'and_chr >= 2.3']
});

```

## 加载框架

我们可以使用 NPM 安装框架文件。使用命令行界面（CLI），我们可以编译Sass文件。以下是加载框架的命令 -

```
npm install foundation-sites --save

```

运行上述命令行代码后，您将得到以下几行 -

![基础 sass](img/39962d44dc8e08dfea537821da47ad6d.png)

### 手动编译

可以根据您的构建过程将框架文件添加为导入路径，但该路径将是相同的*packages_folder/foundation-sites/scss*。*@import*语句包含在*Foundation-sites.scss*文件的顶部。给定代码中的下一行在**调整 CSS 输出**部分中进行了解释。

```
@import 'foundation';
@include foundation-everything;

```

### 使用编译的 CSS

您可以包含预编译的 CSS 文件。CSS 文件有两种类型，即缩小的和未缩小的。缩小版本用于生产，未缩小版本用于直接编辑框架CSS。

```
<link rel = "stylesheet" href = "node_modules/foundation-sites/dist/foundation-sites.css">
<link rel = "stylesheet" href = "node_modules/foundation-sites/dist/foundation-sites.min.css">

```

## 调整 CSS 输出

对于各种组件，Foundation 输出由许多类组成。它用于控制框架的CSS输出。添加以下单行代码以一次包含所有组件。

```
@include foundation-everything;

```

以下是您在 scss 文件中编写上述代码时导入的组件列表。不需要的组件可以注释掉。*您可以在Your_folder_name/node_modules/foundation-sites/scss/foundation.scss*文件中查看以下给定的代码行。

```
@import 'foundation';

@import 'grid/grid';
@import 'typography/typography';
@import 'forms/forms';
@import 'components/visibility';
@import 'components/float';
@import 'components/button';
@import 'components/button-group';
@import 'components/accordion-menu';
@import 'components/accordion';
@import 'components/badge';
@import 'components/breadcrumbs';
@import 'components/callout';
@import 'components/close-button';
@import 'components/drilldown';
...
...
...
//so on....

```

## 设置文件

设置文件包含在整个基础项目中，即*_settings.scss*。如果您使用 Yeti Launch 或 CLI 创建 Foundation for Sites 项目，则可以在 src/assets/scss/ 下找到设置文件。

*我们已经使用 npm 安装了 Foundation，因此您可以在your_folder_name/node_modules/foundation-sites/scss/settings/_settings.scss*下找到包含的设置文件。您可以将其移至您自己的 Sass 文件中进行使用。

如果您无法使用变量进行自定义，您可以编写自己的 CSS。以下是一组变量，它们更改按钮的默认样式。

```
$button-padding: 0.85em 1em;
$button-margin: 0 $global-margin $global-margin 0;
$button-fill: solid;
$button-background: $primary-color;
$button-background-hover: scale-color($button-background, $lightness: -15%);
$button-color: #fff;
$button-color-alt: #000;
$button-radius: $global-radius;

$button-sizes: (
   tiny: 0.6rem,
   small: 0.75rem,
   default: 0.9rem,
   large: 1.25rem,
);
$button-opacity-disabled: 0.25;

```