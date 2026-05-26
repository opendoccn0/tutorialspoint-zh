# Matplotlib - 环境设置

Matplotlib 及其依赖包在标准 Python 包存储库中以 Wheel 包的形式提供，并且可以使用 `pip` 包管理器安装在 Windows、Linux 以及 MacOS 系统上。

```
pip3 install matplotlib
```

如果未为所有用户安装 Python 2.7 或 3.4 版本，则需要安装 Microsoft Visual C++ 2008（Python 2.7 为 64 位或 32 位）或 Microsoft Visual C++ 2010（Python 3.4 为 64 位或 32 位）可再发行软件包。

如果您在 Mac 上使用 Python 2.7，请执行以下命令 -

```
xcode-select –install
```

执行上述命令后，可以编译 `subprocess32` - 依赖项。

在极旧版本的 Linux 和 Python 2.7 上，您可能需要安装 `subprocess32` 的主版本。

Matplotlib 需要大量依赖项 -

*   Python（>= 2.7 或 >= 3.4）
*   `numpy`
*   `setuptools`
*   `dateutil`
*   `pyparsing`
*   `libpng`
*   `pytz`
*   `freetype`
*   `cycler`
*   `six`

您还可以选择安装许多软件包以启用更好的用户界面工具包。

*   `tk`
*   `PyQt4`
*   `PyQt5`
*   `pygtk`
*   `wxPython`
*   `pycairo`
*   `tornado`

为了更好地支持动画输出格式和图像文件格式、LaTeX等，您可以安装以下内容 -

*   `ffmpeg`/`avconv`
*   `ImageMagick`
*   `Pillow` (>=2.0)
*   LaTeX 和 GhostScript（用于使用 LaTeX 渲染文本）。