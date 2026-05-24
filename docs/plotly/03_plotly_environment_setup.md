# Plotly - 环境设置

* * *

本章重点介绍如何借助 Plotly 在 Python 中进行环境搭建。

## Python包的安装

始终建议使用 Python 的虚拟环境功能来安装新包。以下命令在指定文件夹中创建虚拟环境。

```
python -m myenv

```

要激活如此创建的虚拟环境，请运行**bin子文件夹中的****激活**脚本，如下所示。

 **```
source bin/activate

```

现在我们可以使用 pip 实用程序安装plotly 的Python 包，如下所示。

```
pip install plotly

```

您可能还想安装**Jupyter Notebook应用程序，它是****Ipython**解释器的基于 Web 的界面。

```
pip install jupyter notebook

```

首先，您需要在网站上创建一个帐户，网址为[https://plot.ly](https://plot.ly)。您可以使用此处提到的链接[https://plot.ly/api_signup](https://chart-studio.plot.ly/Auth/login/?action=signup&next=%2Fsettings%2Fapi#/)进行注册，然后成功登录。

![登录页面](img/1048637a2d1d4e58f2060cbbb8afde78.png)

接下来，从仪表板的设置页面获取 API 密钥。

![设置页面](img/b6a0650c927063ab657856ba9d7c5843.png)

**使用您的用户名和 API 密钥在Python 解释器**会话上设置凭据。

```
import plotly
plotly.tools.set_credentials_file(username='test', 
api_key='********************')

```

您的主目录下的.plotly**子文件夹**中会创建一个名为**credentials**的特殊文件。它看起来类似于以下内容 -

 **```
{
   "username": "test",
   "api_key": "********************",
   "proxy_username": "",
   "proxy_password": "",
   "stream_ids": []
}

```

为了生成绘图，我们需要从plotly包中导入以下模块 -

```
import plotly.plotly as py
import plotly.graph_objs as go

```

**plotly.plotly 模块**包含帮助我们与 Plotly 服务器通信的函数。**plotly.graph_objs模块**中的函数生成图形对象****