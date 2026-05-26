# Ruby - 环境设置

## 本地环境设置

如果您仍然愿意为 Ruby 编程语言设置环境，那么让我们继续。本教程将教您与环境设置相关的所有重要主题。我们建议您首先浏览以下主题，然后再继续 -

*   [Linux/Unix 上的 Ruby 安装](/ruby/ruby_installation_unix.htm)- 如果您计划在 Linux/Unix 机器上安装开发环境，请阅读本章。
*   [Windows 上的 Ruby 安装](/ruby/ruby_installation_windows.htm)- 如果您计划在 Windows 计算机上安装开发环境，请阅读本章。
*   [Ruby 命令行选项](/ruby/ruby_command_line_options.htm)- 本章列出了所有可以与 Ruby 解释器一起使用的命令行选项。
*   [Ruby 环境变量](/ruby/ruby_environment_variables.htm)- 本章列出了使 Ruby 解释器正常工作所需设置的所有重要环境变量。

## 流行的 Ruby 编辑器

要编写 Ruby 程序，您需要一个编辑器 -

*   如果您使用的是 Windows 计算机，则可以使用任何简单的文本编辑器，例如`记事本`或`Edit plus`。
*   [`VIM`](http://vim.sourceforge.net/)（Vi IMproved）是一个非常简单的文本编辑器。这在几乎所有 Unix 机器上都可用，现在 Windows 上也可用。否则，您可以使用您最喜欢的`vi`编辑器来编写 Ruby 程序。
*   [`RubyWin`](https://homepage1.nifty.com/markey/ruby/rubywin/index_e.html "鲁比温")是一个适用于 Windows 的 Ruby 集成开发环境 (IDE)。
*   对于 Windows 用户来说，Ruby 开发环境[（`RDE`）](https://homepage2.nifty.com/sakazuki/rde_en/ "RDE")也是一个非常好的 IDE。

## 交互式Ruby (`IRb`)

`Interactive Ruby (IRb)` 提供了一个用于实验的 shell。在 `IRb` shell 中，您可以立即逐行查看表达式结果。

该工具随 Ruby 安装一起提供，因此您无需执行额外操作即可让 `IRb` 正常工作。

只需在命令提示符处输入`irb`，交互式 Ruby 会话就会启动，如下所示 -

```
$irb
irb 0.6.1(99/09/16)
irb(main):001:0> def hello
irb(main):002:1> out = "Hello World"
irb(main):003:1> puts out
irb(main):004:1> end
nil
irb(main):005:0> hello
Hello World
nil
irb(main):006:0>
```

不要担心我们在这里做了什么。您将在后续章节中学习所有这些步骤。

## 下一步是什么？

我们假设现在您已经有了一个可用的 Ruby 环境，并且您已准备好编写第一个 Ruby 程序。下一章将教你如何编写 Ruby 程序。