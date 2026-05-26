# 使用 Sass

Sass 通过 CSS 的扩展为基础语言提供了强大的支持，更加强大和稳定。您可以通过三种不同的方式使用 Sass：

*   作为命令行工具
*   作为 Ruby 模块
*   作为 Rack 启用框架的插件

如果您在 Windows 上使用 Sass，那么您需要先安装 `Ruby`。有关安装 Ruby 的更多信息，请参阅 [Sass 安装](/sass/sass_installation.htm) 章节。

下表显示了用于执行 Sass 代码的命令：

| S. 编号 | 命令与说明 |
| :--- | :--- |
| 1 | `sass input.scss output.css` 它用于从命令行运行 Sass 代码。 |
| 2 | `sass --watch input.scss:output.css` 它通知 Sass 监视该文件并在 Sass 文件发生更改时更新 CSS。 |
| 3 | `sass --watch app/sass:public/stylesheets` 如果 Sass 目录中包含许多文件，则用于监视整个目录。 |

## Rack 插件

`Rack` 是一个 Web 服务器接口，用于在 Ruby 中开发 Web 应用程序。有关 Rack 的信息，请访问此[链接](https://rack.github.io/)。

您可以使用 `config` 文件夹下的 `environment.rb` 文件在 `Rails 3` 版本中启用 Sass。使用以下代码为 Rails 3 启用 Sass：

```ruby
config.gem "sass"
```

您可以在 Rails 3（及以上版本）的 `Gemfile` 中使用以下行，如下所示：

```ruby
gem "sass"
```

## Rails 集成

`Rails` 是一个开源 Web 框架，它使用 JSON、HTML、CSS 和 JavaScript 等 Web 标准来显示用户界面。要使用 Rails，您需要具备 Ruby 和面向对象编程的基本知识。[在此处](/ruby-on-rails/index.htm) 了解有关 Rails 框架的更多信息。

如果您想在 Rack 应用程序中启用 Sass，请将以下行添加到 `config.ru` 文件中，该文件位于应用程序的根目录中：

```ruby
require 'sass/plugin/rack'
use Sass::Plugin::Rack
```

## Merb 集成

`Merb` 是一个 Web 应用程序框架，为 Rails 提供速度和模块化。要了解有关 Merb 的更多信息，只需打开此[链接](https://web.archive.org/web/20081204002911/http://merbivore.com/)。

您可以通过将以下行添加到 `config/dependency.rb` 文件中来启用 Merb 中的 Sass：

```ruby
dependency "merb-haml"
```

## 缓存

Sass 缓存模板和部分等文档，除非它们发生更改，否则无需解析即可重用它们。它使 Sass 文件的编译速度更快，并且当模板分为单独的文件并将其全部导入到一个大文件中时，效果会更好。如果删除缓存文件，下次编译时会再次生成。

## 选项

您可以使用以下行在 Rails 的 `environment.rb` 文件或 Rack 应用程序的 `config.ru` 文件中设置选项：

```ruby
Sass::Plugin.options[:style] = :compact
```

您还可以使用以下行在 Merb 的 `init.rb` 文件中设置选项：

```ruby
Merb::Plugin.config[:sass][:style] = :compact
```

Sass 和 SCSS 有一些可用选项，如下表所述：

| S. 编号 | 选项和说明 |
| :--- | :--- |
| 1 | `:style` 它显示输出的样式。 |
| 2 | `:syntax` 您可以对 Sass 使用缩进语法，对 SCSS 使用 CSS 扩展语法。 |
| 3 | `:property_syntax` 它使用缩进语法来利用属性。如果不正确，则会抛出错误。例如，考虑 `background: #F5F5F5`，其中 `background` 是属性名称，`#F5F5F5` 是其属性值。属性名称后必须使用冒号。 |
| 4 | `:cache` 它加快了 Sass 文件的编译速度。默认情况下它设置为 `true`。 |
| 5 | `:read_cache` 如果未设置 `cache` 且设置了 `read_cache`，则仅读取 Sass 文件。 |
| 6 | `:cache_store` 通过将其设置为 `Sass::CacheStores::Base` 的实例，它可用于存储和访问缓存结果。 |
| 7 | `:never_update` 如果模板文件发生更改，它永远不应该更新 CSS 文件。默认情况下它设置为 `false`。 |
| 8 | `:always_update` 每当模板文件发生更改时，它都应该更新 CSS 文件。 |
| 9 | `:always_check` 每当服务器启动时，它都应该检查更新。如果 Sass 模板文件中有更新，它将重新编译并覆盖 CSS 文件。 |
| 10 | `:poll` 它通过将其设置为 `true` 来使用 `Sass::Plugin::Compiler#watch` 的轮询后端（监视 CSS 文件的模板和更新）。 |
| 11 | `:full_exception` 每当生成的 CSS 文件中的 Sass 代码发生异常时，它都会显示错误描述。它显示发生错误的行号以及 CSS 文件中的源代码。 |
| 12 | `:template_location` 它提供应用程序中模板目录的路径。 |
| 13 | `:css_location` 它提供应用程序中 CSS 样式表的路径。 |
| 14 | `:unix_newline` 通过将其设置为 `true`，它在写入文件时提供 Unix 风格的换行符。 |
| 15 | `:filename` 它是正在显示并用于报告错误的文件名的名称。 |
| 16 | `:line` 它指定 Sass 模板的第一行并显示错误的行号。 |
| 17 | `:load_paths` 它用于加载使用 `@import` 指令包含的 Sass 模板的路径。 |
| 18 | `:filesystem_importer` 它用于从使用 `Sass::Importers::Base` 子类处理字符串加载路径的文件系统导入文件。 |
| 19 | `:sourcemap` 它生成指示浏览器查找 Sass 样式的源映射。它使用三个值：<br>`:auto` - 它包含相对 URI。如果没有相对 URI，则使用 `file:` URI。<br>`:file` - 它使用 `file:` URI，在本地工作，而不是在远程服务器上。<br>`:inline` - 它包含源映射中的源文本，用于创建大型源映射文件。 |
| 20 | `:line_numbers` 通过将其设置为 `true`，它会显示 CSS 文件中报告的错误的行号。 |
| 21 | `:trace_selectors` 当它设置为 `true` 时，它有助于跟踪导入和混合的选择器。 |
| 22 | `:debug_info` 当设置为 `true` 时，它使用行号和文件提供 Sass 文件的调试信息。 |
| 23 | `:custom` 它使数据可供单独应用程序中的 Sass 函数使用。 |
| 24 | `:quiet` 它将其设置为 `true` 来禁用警告。 |

## 编码

Sass 通过指定以下 CSS 规范来使用样式表的字符编码：

*   首先，它检查 Unicode 字节，然后检查 `@charset` 声明，然后检查 Ruby 字符串编码。
*   接下来，如果未设置任何内容，则它将字符集编码视为 `UTF-8`。
*   使用 `@charset` 声明显式确定字符编码。只需在样式表的开头使用 `@charset "encoding-name"`，Sass 就会假设这是给定的字符编码。
*   如果 Sass 的输出文件包含非 ASCII 字符，那么它将使用 `@charset` 声明。

## 语法选择

您可以使用 Sass 命令行工具确定在 Sass 模板中使用哪种语法。默认情况下，Sass 使用[缩进语法](/sass/sass_syntax.htm)，这是基于 CSS 的 SCSS 语法的替代方案。您可以使用 `scss` 命令行程序，它与 `sass` 程序类似，但默认情况下，它认为语法是 SCSS。