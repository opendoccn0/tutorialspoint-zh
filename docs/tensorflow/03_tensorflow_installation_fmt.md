# TensorFlow - 安装

## 步骤 1 - 验证 Python 版本

要安装 TensorFlow，在系统中安装“Python”非常重要。Python 3.4+ 版本被认为是开始安装 TensorFlow 的最佳版本。

请考虑以下步骤在 Windows 操作系统中安装 TensorFlow。

验证正在安装的`python`版本。

![安装的Python版本](img/2cb64e028263d19fed71d7ee899509ce.png)

## 步骤 2 - 选择安装机制

用户可以选择任何机制在系统中安装 TensorFlow。我们推荐“pip”和“Anaconda”。`pip`是Python中用于执行和安装模块的命令。

在安装 TensorFlow 之前，我们需要在系统中安装 Anaconda 框架。

![安装蟒蛇](img/673a9a207d1853cee1c716b24c02118c.png)

安装成功后，通过`conda`命令检查命令提示符。命令的执行如下所示 -

![Conda命令执行](img/cec0cad4e81070ee333d97d74fe0df06.png)

## 步骤 3 - 初始化 TensorFlow 安装

执行以下命令来初始化 TensorFlow 的安装 -

```
conda create --name tensorflow python = 3.5
```

![TensorFlow的安装](img/9016837a3ce3fe723692881c8ddd142a.png)

它会下载 TensorFlow 设置所需的必要包。

## 步骤 4 - 激活 TensorFlow 模块

成功设置环境后，激活 TensorFlow 模块非常重要。

```
activate tensorflow
```

![环境设置](img/f56627099d3217d68a1ca61f89bd32a2.png)

## 步骤 5 - 使用 pip 安装 TensorFlow

使用`pip`在系统中安装“Tensorflow”。用于安装的命令如下 -

```
pip install tensorflow
```

和，

```
pip install tensorflow-gpu
```

![点安装](img/0e0aec16310d9e3970b8d3f088490c7e.png)

![Pip 安装 TensorFlow](img/015912091705dc897b02cee89d22d036.png)

## 步骤 6 - 验证安装

安装成功后，了解TensorFlow的示例程序执行情况很重要。

以下示例帮助我们了解 TensorFlow 中的基本程序创建“Hello World”。

![你好世界示例](img/1a1d324889a1df7efd61fa705d1c58b7.png)

第一个程序实现的代码如下 -

```
>> activate tensorflow
>> python (activating python shell)
>> import tensorflow as tf
>> hello = tf.constant('Hello, Tensorflow!')
>> sess = tf.Session()
>> print(sess.run(hello))
```