# MongoEngine - 安装

要使用 MongoEngine，您需要已经安装了 MongoDB，并且 MongoDB 服务器应该按照前面所述运行。

安装 MongoEngine 最简单的方法是使用 `PIP` 安装程序。

```
pip install mongoengine
```

如果您的 Python 安装没有安装 `Setuptools`，您必须从 [https://github.com/MongoEngine/mongoengine](https://github.com/MongoEngine/mongoengine) 下载 `MongoEngine` 并运行以下命令 -

```
python setup.py install
```

`MongoEngine` 有以下依赖项 -

*   `pymongo>=3.4`
*   `六>=1.10.0`
*   `dateutil>=2.1.0`
*   `Pillow>=2.0.0`

要验证安装是否正确，请运行导入命令并检查版本，如下所示 -

```
>>> import mongoengine
>>> mongoengine.__version__
'0.19.1'
```