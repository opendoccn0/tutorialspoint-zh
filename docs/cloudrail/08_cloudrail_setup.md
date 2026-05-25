# Cloudrail - 设置

* * *

## 注册 CloudRail 应用程序

使用此链接创建新应用程序（您可能必须先登录） - [https://developers.cloudrail.com](https://developers.cloudrail.com)您可以在应用程序摘要中找到您的 CloudRail 许可证密钥。

## 注册 Facebook 应用程序

使用此链接创建一个新应用程序（您可能必须先登录） - [https://developers.facebook.com/apps/](https://developers.facebook.com/apps/)。然后单击“添加新应用程序”按钮，选择“基本设置”并创建一个新应用程序。在仪表板部分，您可以找到您的应用程序密钥（客户端 ID）和应用程序密钥（客户端密钥）。

转到“添加产品”并选择“Facebook 登录”。将重定向 URI 设置为**'http://localhost:12345/auth/redirect/facebook'**。

## 注册 Twitter 应用程序

使用此链接创建新应用程序（您可能必须先登录） - [https://apps.twitter.com/](https://apps.twitter.com/)单击“创建新应用程序”按钮并填写所需的详细信息。单击“密钥和访问令牌”，您将找到您的应用程序密钥（客户端 ID）和应用程序密钥（客户端密钥）。将重定向 URI 设置为**'http://localhost:12345/auth/redirect/twitter'**。

## 初始化一个新的 Node.js 项目

确保您已安装 Node.js，创建一个新文件夹，初始化 package.json**并**通过在控制台中发出以下命令（或非 Unix 操作系统上的等效命令）安装**Express**和**CloudRail -**

```
mkdir myProject
cd myProject
npm init
npm i --save express cloudrail-si

```