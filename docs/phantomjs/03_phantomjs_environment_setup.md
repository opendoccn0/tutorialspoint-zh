# PhantomJS - 环境设置

* * *

**PhantomJS 是一款免费软件，根据BSD 许可证**分发。它易于安装，并提供多种执行脚本的功能。PhantomJS可以轻松运行在Windows、Linux、Mac等多种平台上。

要下载 PhantomJS，您可以访问 – [http://phantomjs.org/](http://phantomjs.org/)，然后单击下载选项。

## 对于 Windows

下载页面显示了不同操作系统的下载选项。下载 zip 文件，解压它，您将获得一个可执行文件**phantom.exe**。将 PATH 环境变量设置为 phantom.exe 文件的路径。打开新的命令提示符并输入**phantomjs –v**。它应该为您提供正在运行的 PhantomJS 的当前版本。

## 对于 MAC OS X

下载适用于 MAC OS 的 PhantomJS zip 文件并解压内容。下载内容后，将 PhantomJS 移动到 – **/usr/local/bin/**。在终端执行 PhantomJS 命令 phantomjs –v ，它应该会给你 PhantomJS 的版本描述。

## Linux 64 位

下载适用于 Linux 64 位的 PhantomJS zip 文件并解压内容。下载内容后，将 PhantomJS 文件夹移动到**/usr/local/share/**并**创建一个符号链接**-

```
sudo mv $PHANTOM_JS /usr/local/share 
sudo ln -sf /usr/local/share/$PHANTOM_JS/bin/phantomjs /usr/local/bin.

```

在终端执行 phantomjs –v ，它应该给出 PhantomJS 的版本。

## Linux 32 位

下载适用于 Linux 32 位的 PhantomJS zip 文件并解压内容。下载内容后，将 PhantomJS 文件夹移动到**/usr/local/share/**并创建一个符号链接 -

```
sudo mv $PHANTOM_JS /usr/local/share 
sudo ln -sf /usr/local/share/$PHANTOM_JS/bin/phantomjs /usr/local/bin.

```

在终端执行 phantomjs –v ，它应该给出 PhantomJS 的版本。

PhantomJS 源代码也可以通过单击以下链接从 git 存储库获取 – [https://github.com/ariya/phantomjs/](https://github.com/ariya/phantomjs/)

要在 PhantomJS 中运行脚本，命令如下 -

```
phantomjs jsfile arg1 arg2… 

```