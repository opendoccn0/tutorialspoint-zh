# SoapUI - 请求和响应

* * *

## 请求设置

在这里，我们将执行货币从 INR 到 USD 的转换。

*   货币来源 – INR
*   货币 – 美元

接下来，在问号位置输入这些输入，该输入将作为请求 XML 发送。将这些值放入相应的 XML 标签后，单击“提交请求”按钮以检查响应。

![提交请求](img/1f1d8934b79bed5e2b12589d5bdb599d.png)

## 回复

提交请求后，Web 服务请求将由 Web 服务器处理并发回响应，如以下屏幕截图所示。

通过阅读响应，可以得出结论：1 单位 INR = 0.0147 单位 USD。

![网络服务器响应](img/ea4c8a8c9912cd97a099a3a4d8f87377.png)

## HTTP请求

SOAP 消息通过 HTTP 协议传输。要查看 HTTP 请求，请单击 SoapUI 请求窗口（左侧）中的 RAW。

![HTTP请求](img/f7bd106aeb13067608850a2081e9e788.png)

请求被发布到网络服务器。因此，使用了Http的POST方法。

SOAP请求在http消息体中传输，如下所示。

```
POST http://www.webservicex.com/currencyconvertor.asmx HTTP/1.1 
Accept-Encoding: gzip,deflate 
Content-Type: text/xml;charset = UTF-8 
SOAPAction: "http://www.webserviceX.NET/ConversionRate" 
Content-Length: 353 
Host: www.webservicex.com 
Connection: Keep-Alive 
User-Agent: Apache-HttpClient/4.1.1 (java 1.5) 

```

## HTTP响应

单击 SOAP-UI 响应窗口中的“RAW”选项卡可了解如何通过 HTTP 发送响应。

处理完请求后，会显示http响应代码（200），这意味着处理成功。Web 服务器已成功处理它。

SOAP 响应作为 HTTP 消息正文的一部分发送回客户端。

```
HTTP/1.1 200 OK 
Cache-Control: private, max-age = 0 
Content-Type: text/xml; charset = utf-8 
Content-Encoding: gzip 
Vary: Accept-Encoding 
Server: Microsoft-IIS/7.0 
X-AspNet-Version: 4.0.30319 
X-Powered-By: ASP.NET 
Date: Sun, 22 Jan 2017 19:39:31 GMT 
Content-Length: 316 

```

![HTTP响应](img/a5e22b39e935f769962a1777b3b16012.png)

以下 HTTP 代码用于由 Web 服务器发送响应，对于调试非常有用。

| HTTP 代码 | 描述 |
| **1xx：** | **信息性**- 这意味着已收到请求并且有一个持续的过程。 |
| **2xx：** | **成功**- 该操作被成功接收、理解和接受。 |
| **3xx：** | **重定向**- 这意味着必须采取进一步的操作才能完成请求。 |
| **4xx：** | **客户端错误**- 这意味着请求包含错误的语法或无法满足。 |
| **5xx：** | **服务器错误**- 服务器未能满足明显有效的请求。 |