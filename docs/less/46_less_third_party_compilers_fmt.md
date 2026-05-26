# LESS - 第三方编译器

## Node.js 编译器

以下是用于 LESS 的 Node.js 编译器。

### [无 grunt 贡献](https://github.com/gruntjs/grunt-contrib-less)

Grunt 是一个 Node 任务运行程序。每次您对 LESS 文件提交更改时，它都会编译您的样式表。

### [免组装](https://github.com/assemble/assemble-less)

`assemble-less` 是一个强大的 `grunt` 插件，用于将 LESS 文件编译为 CSS。`less` 任务提取 JSON 和 Lo - dash(下划线) 模板来定义 LESS 包、UI 组件、压缩样式表或主题。

### [少咽口水](https://github.com/plus3network/gulp-less)

它是 Gulp 的 LESS 插件。`gulp-minify-css` 用于缩小 CSS。`gulp-sourcemaps` 用于生成 sourcemaps 库。

### [课间休息](https://github.com/twitter/recess)

它是一个基于 LESS 构建的开源工具，有助于优化 CSS 代码。它使 CSS 代码保持无错误、干净且易于管理。

### [无自动](https://github.com/jgonera/autoless)

它是一个 `*.less` 文件观察器。它包含依赖性跟踪和跨平台通知。

### [连接 Less.js 中间件](https://github.com/emberfeather/less.js-middleware)

它用于允许连接 JS 框架处理 LESS 文件。它根据请求编译源文件并缓存编译后的数据以供下一个请求。

## 其他技术

以下是一些可以帮助您编译 LESS 代码的其他技术。

### Wro4j 运行器 CLI

您可以下载 [wro4j-runner.jar](https://wro4j.readthedocs.io/en/stable/wro4jRunner/) 并使用以下命令在 CSS 中编译 LESS 代码：

```
java -jar wro4j-runner-1.5.0-jar-with-dependencies.jar --preProcessors lessCss
```

您可以访问以下链接了解有关 [Wro4j Runner CLI 的更多信息](https://code.google.com/p/wro4j/wiki/wro4jRunner)。

### CSS::LESSp

该模块用于解析 LESS 文件并将其编译为 CSS 文件。以下是用于编译的命令：

```
lessp.pl styles.less > styles.css
```

您可以访问以下链接了解有关 [CSS::LESSp 的更多信息](http://search.cpan.org/~drinchev/CSS-LESSp/lib/CSS/LESSp.pm)。

### Windows 脚本宿主

以下是将在 Windows 上运行的命令行编译器：

```
cscript //nologo lessc.wsf input.less [output.css] [-compress]
```

**或者**

```
lessc input.less [output.css] [-compress]
```

您可以访问以下链接了解有关 [Windows 版 Less.js 的更多信息](https://github.com/duncansmart/less.js-windows)。

### 无点

以下是在 Windows 上运行 `dotless` 的命令行编译器：

```
dotless.Compiler.exe [-switches] <inputfile> [outputfile]
```

您可以访问以下链接了解更多关于 [dotless](http://www.dotlesscss.org/)。