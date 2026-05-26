# Pycharm - Pyramid

## 创建Pyramid项目

您可以使用 PyCharm 编辑器的欢迎窗口创建`Pyramid Framework`的项目。

用户可以设置项目的解释器和 Python 位置，默认选择脚手架和模板语言。Pyramid 框架中的脚手架使用 URL 调度来映射 URL 并查看代码和 SQLAlchemy 的持久性属性。

![Pyramid框架](img/d4631fb63e22734da8b94f373c102687.png)

## 安装项目依赖

PyCharm 编辑器将询问用户`setup.py`文件中所需的软件包列表，并提示用户下载所需的软件包。

![设置](img/7bb92d3ddd10f00b181319106ea66d88.png)

以开发模式安装项目（更多详细信息请参阅 Pyramid 官方文档）。用户应通过菜单“工具”->“运行 `setup.py`”选项运行 `python setup.py`。

![工具设置](img/a5522fef54606d82d7dd57023c2ad336.png)

用户应在运行 `.py` 文件时选择“开发任务”，如下窗口所示：

![开发任务](img/be7787d882d81876dcb305acd2caff8b.png)

## 初始化数据库

使用名为`initialize <project_name>`的控制台脚本初始化数据库非常重要，使用以下命令：

```
initialize_pyramiddemo_db development.ini
```

## 运行项目

用户可以通过运行项目来启动服务器，它将显示结果，如下所示：

![项目名](img/5fc36b749ff5892a7e21039a4d107bdb.png)