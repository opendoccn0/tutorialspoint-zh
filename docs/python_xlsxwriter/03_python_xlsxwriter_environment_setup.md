# Python XlsxWriter - 环境设置

* * *

## 使用 PIP 安装 XlsxWriter

安装 XlsxWriter 最简单且推荐的方法是使用**PIP**安装程序。使用以下命令安装XlsxWriter（最好在虚拟环境中）。

```
pip3 install xlsxwriter

```

## 从 Tarball 安装

另一种选择是从其源代码安装 XlsxWriter，托管在[https://github.com/jmcnamara/XlsxWriter/](https://github.com/jmcnamara/XlsxWriter/)。下载最新的源 tarball 并使用以下命令安装库 -

```
$ curl -O -L http://github.com/jmcnamara/XlsxWriter/archive/main.tar.gz

$ tar zxvf main.tar.gz
$ cd XlsxWriter-main/
$ python setup.py install

```

## 从 GitHub 克隆

您还可以克隆 GitHub 存储库并从中安装。

```
$ git clone https://github.com/jmcnamara/XlsxWriter.git

$ cd XlsxWriter
$ python setup.py install

```

要确认 XlsxWriter 是否已正确安装，请从 Python 提示符中检查其版本 -

```
>>> import xlsxwriter
>>> xlsxwriter.__version__
'3.0.2'

```