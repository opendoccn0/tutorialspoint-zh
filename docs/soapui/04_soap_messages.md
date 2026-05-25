# SOAP - 消息

* * *

SOAP 消息是一个普通的 XML 文档，包含以下元素 -

*   **信封**- 定义消息的开始和结束。它是一个强制性要素。

*   **标头**- 包含在中间点或最终端点处理消息时使用的消息的任何可选属性。它是一个可选元素。

*   **正文**- 包含包含正在发送的消息的 XML 数据。它是一个强制性要素。

*   **故障**- 可选的故障元素，提供有关处理消息时发生的错误的信息。

所有这些元素都在 SOAP 信封的默认命名空间中声明 -

[https://www.w3.org/2001/12/soap-envelope](https://www.w3.org/2001/12/soap-envelope)

SOAP 编码和数据类型的默认命名空间是 -

[https://www.w3.org/2001/12/soap-encoding](https://www.w3.org/2001/12/soap-encoding)

**注**- 所有这些规格均可能发生变化。因此，请不断更新 W3 网站上提供的最新规格。

## SOAP - 消息结构

以下块描述了 SOAP 消息的一般结构 -

```
<?xml version = "1.0"?> 
<SOAP-ENV:Envelope 
xmlns:SOAP-ENV = "http://www.w3.org/2001/12/soap-envelope" 
SOAP-ENV:encodingStyle = "http://www.w3.org/2001/12/soap-encoding">  
   <SOAP-ENV:Header> 
      ... 
      ... 
   </SOAP-ENV:Header>  
   <SOAP-ENV:Body> 
      ... 
      ... 
      <SOAP-ENV:Fault> 
         ... 
         ... 
      </SOAP-ENV:Fault>  
   </SOAP-ENV:Body>  
</SOAP_ENV:Envelope> 

```