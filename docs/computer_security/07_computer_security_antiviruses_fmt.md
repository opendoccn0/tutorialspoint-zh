# 计算机安全 - 防病毒

在上一章中，我们了解了如何保护计算机的安全，其中一点是安装和更新防病毒软件。如果没有该软件，您的系统和网络很可能会受到攻击并遭受黑客攻击，并且还可能受到各种病毒的影响。

定期更新防病毒扫描引擎和病毒签名非常重要，我们这样做是因为如果您的系统受到最新恶意软件的攻击，它将被检测到。

## 防病毒引擎基本功能

所有防病毒引擎都具有三个组件来相应地发挥作用。了解这些功能很重要，因为它将帮助我们在需要时更好地手动清除病毒。

*   **扫描** - 当在网络空间中检测到新病毒时，防病毒生产商开始编写程序（更新）来扫描类似的签名字符串。
*   **完整性检查** - 此方法通常检查操作系统中是否有病毒被操纵的文件。
*   **拦截** - 此方法主要用于检测木马，并检查操作系统发出的网络访问请求。

下图显示了防病毒引擎功能的架构。

![防病毒引擎功能](img/76718e47bd83d4ea9823afc709aa2ed4.png)

## 在线病毒检测

如果系统管理员未安装防病毒软件或怀疑文件已被感染。他们会建议使用在线测试防病毒引擎，（根据我的说法）它是最好的引擎之一 - [https://virustotal.com/](https://virustotal.com/)。

问：为什么选择这个选项？

答。这是一项免费且独立的服务。它使用多个防病毒引擎（41 个防病毒引擎），因此其结果将显示所有 41 个引擎。它实时更新引擎。

为了更清楚，请看下面的截图，其中我上传了一个带有病毒的文件，结果是`33/41（检测率）`，这意味着它有病毒并且没有通过级别，所以不应该打开它。

![病毒总数](img/553bcd98378d6693b9ff2cdc422af1db.png)

该网站的一个很好的功能是 URL 检查，在进入网站之前，您可以输入 URL，它会检查您的网站是否已感染并可能对您造成伤害。

我用 URL 进行了测试，结果显示它是干净的，而且也是 100%，因此我可以访问它而不会感染我的计算机。

![网址检查](img/a56d7f2d2947b6682ad3dc236356a58b.png)

## 免费防病毒软件

由于本教程是实践练习，因此我将向您展示在哪里可以获得免费防病毒软件以及在您没有足够预算的情况下从哪里下载。

免费版本的防病毒软件与同一家公司生产的付费版本具有几乎相同的恶意软件检测分数，但商业防病毒软件在安全性能方面存在细微差别，在我们的情况下，我们是系统管理员，我们希望获得最大程度的保护工作环境。

从 PCMagazine ( [http://in.pcmag.com/](http://in.pcmag.com/) )，您可以获得目前评价最高的免费防病毒软件的评论。以下网址您可以自行查看[http://www.pcmag.com/article2/0,2817,2388652,00.asp](http://in.pcmag.com/antivirus-from-pc-ma/37090/feature/the-best-free-antivirus-utilities-for-2016)

让我们详细了解其中一些防病毒软件 -

## Avast 杀毒软件

该防病毒软件在恶意软件拦截和反网络钓鱼测试扫描方面具有良好的成绩，可以从[https://www.avast.com/en-eu/index下载](https://www.avast.com/en-eu/index)

对于服务器安装，您需要商业版本。

![Avast 免费防病毒软件](img/196f61138df45fe7e8ebb0de418e7453.png)

## AVG杀毒软件

可以从[http://www.avg.com/us-en/free-antivirus-download](http://www.avg.com/us-en/free-antivirus-download)下载。对于服务器安装，您需要购买商业版本。

![AVG 免费防病毒软件](img/c77b8657e68e8713e9642d0c749de7f8.png)

## pandas杀毒软件2016

可以从[http://www.pandasecurity.com/usa/homeusers/downloads/下载](http://www.pandasecurity.com/usa/homeusers/downloads/)

它具有以下良好的特点 -

*   `rescue disk`
*   `USB protection`
*   `process monitor`

对于服务器安装，您需要购买商业版本。

![服务器安装](img/0938b9af9bbe7fb642bd47fd84cca1e7.png)

## 比特卫士杀毒软件

可以从[http://www.bitdefender.com/solutions/free.html](http://www.bitdefender.com/solutions/free.html)下载该防病毒软件的一个很好的功能是它可以完全在后台运行。没有配置设置。对于服务器安装，您需要购买商业版本。

![比特卫士杀毒软件](img/13b96a8729f9a89efae9db140e6a2eb6.png)

## 微软安全必备

尽管由于 Microsoft 品牌，它不是最顶级的免费防病毒软件之一，但值得一提的是，Microsoft 本身为您提供了一款免费防病毒软件，称为 Microsoft Security Essentials。

可以从[http://windows.microsoft.com/en-us/windows/security-essentials-download下载](http://windows.microsoft.com/en-us/windows/security-essentials-download)

![微软安全必备](img/9128d21cd198660ed77950777ca90030.png)

## 商业防病毒软件

我应该提到的是，所有免费防病毒软件的生产商也提供其商业版本。根据 PC 杂志，最好的商业防病毒软件是 -

*   卡巴斯基反病毒软件
*   Bitdefender 防病毒增强版 2016
*   迈克菲防病毒增强版 (2016)
*   Webroot SecureAnywhere 防病毒软件 (2015)

请参阅以下链接自行检查 - [http://www.pcmag.com/article2/0,2817,2372364,00.asp](http://in.pcmag.com/antivirus-from-pc-ma/34241/feature/the-best-antivirus-utilities-for-2016)

## 卡巴斯基反病毒软件

可以从[http://www.kaspersky.com/free-Trials/anti-virus下载免费试用版](http://www.kaspersky.com/free-trials/anti-virus)

它在反网络钓鱼方面取得了优异的成绩。它还为计算机中的信用卡保护等安全工具带来了有用的好处。

![卡巴斯基反病毒软件](img/7ec4e11c848cdd62f561d2b4279c4820.png)

## 迈克菲防病毒增强版

它可以作为免费试用版下载 - [http://home.mcafee.com/downloads/OneClickTrial.aspx?culture=en-us](http://home.mcafee.com/downloads/OneClickTrial.aspx?culture=en-us&ctst=1)

它保护所有操作系统，如 Windows、Mac OS、Android 和 iOS 设备。非常好的恶意URL拦截和反钓鱼功能。

![迈克菲防病毒增强版](img/6514310eeaf37ac1c32261596ce65484.png)

## Webroot SecureAnywhere 防病毒软件

它可以作为免费试用版下载 - [http://www.webroot.com/us/en/home/products/av](http://www.webroot.com/us/en/home/products/av)

它的一些突出特点是 -

*   恢复被勒索软件加密的文件
*   使用少量磁盘空间
*   扫描速度非常快
*   处理未知恶意软件
*   包括防火墙

![Webroot SecureAnywhere 防病毒软件](img/77132247d72f342eabe32fc1ca2d6aee.png)