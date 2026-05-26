# Jupyter - 转换笔记本

Jupyter 笔记本文件的扩展名为`.ipynb`。笔记本由笔记本应用程序在网络浏览器中呈现。通过使用文件菜单中的下载选项，可以将其导出为各种文件格式。Jupyter 还有一个`nbconvert`选项形式的命令行界面。默认情况下，`nbconvert`将笔记本导出为 HTML 格式。您可以使用以下命令来达到此目的：

```
jupyter nbconvert mynotebook.ipynb
```

这会将`mynotebook.ipynb`转换为`mynotebook.html`。其他导出格式由`--to`子句指定。

请注意，其他选项包括 `['asciidoc', 'custom', 'html', 'latex', 'markdown', 'notebook', 'pdf', 'python', 'rst', 'script', 'slides']`。

## HTML

HTML 包括“基本”和“完整”模板。您可以在命令行中指定，如下所示：

```
jupyter nbconvert --to html --template basic mynotebook.ipynb
```

## LaTeX

LaTex 是一种专门用于科学排版的文档准备格式。Jupyter 包括“基础”、“文章”和“报告”模板。

```
jupyter nbconvert --to latex --template report mynotebook.ipynb
```

## PDF

要通过 Latex 生成 PDF，请使用以下命令：

```
jupyter nbconvert mynotebook.ipynb --to pdf
```

## 幻灯片

笔记本可以导出为 HTML 幻灯片。该转换在后台使用 Reveal.js。要通过 HTTP 服务器提供幻灯片，请在命令行上添加 `--post serve`。要制作不需要互联网连接的幻灯片，只需将 Reveal.js 库放在`your_talk.slides.html`所在的同一目录中即可。

```
jupyter nbconvert myslides.ipynb --to slides --post serve
```

## Markdown

Markdown 选项将笔记本转换为简单的 Markdown 输出。Markdown 单元格不受影响，代码单元格缩进 4 个空格。

```
jupyter nbconvert --to markdown mynotebook.ipynb
```

## reStructuredText

您可以使用`--to rst`选项将笔记本转换为基本重构文本输出。作为在 Sphinx 文档中嵌入笔记本的起点，它非常有用。

```
jupyter nbconvert --to rst mynotebook.ipynb
```

## 脚本

这是从笔记本中获取 Python（或其他语言，取决于内核）脚本的最简单方法。

```
jupyter nbconvert --to script mynotebook.ipynb
```