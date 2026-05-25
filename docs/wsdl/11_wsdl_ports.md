# WSDL - <端口> 元素

* * *

<port>元素通过指定绑定**的**单个地址来定义单独的端点。

这是指定端口的语法 -

```
<wsdl:definitions .... >
   <wsdl:service .... > *
      <wsdl:port name = "nmtoken" binding = "qname"> *
         <-- extensibility element (1) -->
      </wsdl:port>
   </wsdl:service>
</wsdl:definitions>

```

*   port 元素有两个属性：*name*和*Binding*。

*   name属性在封闭的 WSDL 文档中定义*的*所有端口中提供唯一的名称。

*   绑定属性是指使用WSDL定义的链接规则进行绑定。

*   绑定扩展性元素用于指定端口的地址信息。

*   一个端口不得指定多个地址。

*   端口不得指定地址信息以外的任何绑定信息。

这是示例章节中的一段代码 -

```
<service name = "Hello_Service">
   <documentation>WSDL File for HelloService</documentation>
   <port binding = "tns:Hello_Binding" name = "Hello_Port">
      <soap:address
         location = "http://www.examples.com/SayHello/">
   </port>
</service>

```