# Java XML - 快速指南

# Java XML - 概述

## 什么是XML？

XML 是一种简单的基于文本的语言，旨在以纯文本格式存储和传输数据。它代表可扩展标记语言。以下是 XML 的一些显着特征。

*   XML 是一种标记语言。
*   XML 是一种像 HTML 一样基于标签的语言。
*   XML 标签不像 HTML 那样是预定义的。
*   您可以定义自己的标签，这就是它被称为可扩展语言的原因。
*   XML 标签被设计为具有自描述性。
*   XML 是用于数据存储和数据传输的 W3C 推荐标准。

### 例子

```xml
<?xml version = "1.0"?>
<Class>
   <Name>First</Name>
   <Sections>
      <Section>
         <Name>A</Name>
         <Students>
            <Student>Rohan</Student>
            <Student>Mohan</Student>
            <Student>Sohan</Student>
            <Student>Lalit</Student>
            <Student>Vinay</Student>
         </Students>
      </Section>

      <Section>
         <Name>B</Name>
         <Students>
            <Student>Robert</Student>
            <Student>Julie</Student>
            <Student>Kalie</Student>
            <Student>Michael</Student>
         </Students>
      </Section>
   </Sections>
</Class>
```

## 优点

以下是 XML 提供的优点 -

*   **与技术无关**- 作为纯文本，XML 与技术无关。它可以被任何技术用于数据存储和数据传输目的。
*   **人类可读**- XML 使用简单的文本格式。它是人类可读和可理解的。
*   **可扩展**- 在 XML 中，可以非常轻松地创建和使用自定义标签。
*   **允许验证**- 使用 `XSD`、`DTD` 和 XML 结构可以轻松验证。

## 缺点

以下是使用 XML 的缺点 -

*   **冗余语法**- 通常 XML 文件包含大量重复术语。
*   **详细**- 作为一种详细语言，XML 文件大小会增加传输和存储成本。

# Java XML - 解析器

XML 解析是指通过 XML 文档来访问或修改数据。

## 什么是 XML 解析器？

XML 解析器提供了一种访问或修改 XML 文档中的数据的方法。Java 提供了多种解析 XML 文档的选项。以下是常用于解析 XML 文档的各种类型的解析器。

*   **Dom Parser** - 通过加载文档的完整内容并在内存中创建其完整的层次结构树来解析 XML 文档。
*   **SAX 解析器**- 在基于事件的触发器上解析 XML 文档。不将完整文档加载到内存中。
*   **JDOM 解析器**- 以与 DOM 解析器类似的方式解析 XML 文档，但方式更简单。
*   **StAX Parser** - 以与 SAX 解析器类似的方式解析 XML 文档，但更有效。
*   **XPath 解析器**- 基于表达式解析 XML 文档，并与 `XSLT` 广泛结合使用。
*   **DOM4J Parser** - 使用 Java Collections Framework 解析 XML、XPath 和 `XSLT` 的 java 库。它提供对 `DOM`、`SAX` 和 `JAXP` 的支持。

有 `JAXB` 和 `XSLT` API 可用于以面向对象的方式处理 XML 解析。我们将在本教程的后续章节中详细阐述每个解析器。

# Java DOM 解析器 - 概述

文档对象模型 (`DOM`) 是万维网联盟 (`W3C`) 的官方推荐。它定义了一个接口，使程序能够访问和更新 XML 文档的样式、结构和内容。支持 `DOM` 的 XML 解析器实现此接口。

## 何时使用？

您应该在以下情况下使用 `DOM` 解析器：

*   您需要了解很多有关文档结构的信息。
*   您需要移动 XML 文档的各个部分（例如，您可能想要对某些元素进行排序）。
*   您需要多次使用 XML 文档中的信息。

## 你得到什么？

当您使用 `DOM` 解析器解析 XML 文档时，您会得到一个包含文档所有元素的树结构。`DOM` 提供了多种可用于检查文档内容和结构的函数。

## 优点

`DOM` 是操作文档结构的通用接口。其设计目标之一是为一个 `DOM` 兼容解析器编写的 Java 代码应该可以在任何其他 `DOM` 兼容解析器上运行，而无需进行任何修改。

## DOM接口

`DOM` 定义了多个 Java 接口。以下是最常见的接口 -

*   **Node** - `DOM` 的基本数据类型。
*   **元素**- 您要处理的绝大多数对象都是元素。
*   **Attr** - 表示元素的属性。
*   **文本**- 元素或属性的实际内容。
*   **文档**- 代表整个 XML 文档。`Document` 对象通常称为 `DOM` 树。

## 常见的 DOM 方法

当您使用 `DOM` 时，您会经常使用以下几种方法 -

*   `Document.getDocumentElement()` - 返回文档的根元素。
*   `Node.getFirstChild()` - 返回给定节点的第一个子节点。
*   `Node.getLastChild()` - 返回给定节点的最后一个子节点。
*   `Node.getNextSibling()` - 这些方法返回给定节点的下一个兄弟节点。
*   `Node.getPreviousSibling()` - 这些方法返回给定节点的前一个兄弟节点。
*   `Node.getAttribute(attrName)` - 对于给定的节点，它返回具有请求名称的属性。

# Java DOM 解析器 - 解析 XML 文档

## 使用 JDOM 的步骤

以下是使用 `JDOM` 解析器解析文档时使用的步骤。

*   导入XML相关的包。
*   创建文档生成器
*   从文件或流创建文档
*   提取根元素
*   检查属性
*   检查子元素

### 导入XML相关包

```java
import org.w3c.dom.*;
import javax.xml.parsers.*;
import java.io.*;
```

### 创建文档生成器

```java
DocumentBuilderFactory factory =
DocumentBuilderFactory.newInstance();
DocumentBuilder builder = factory.newDocumentBuilder();
```

### 从文件或流创建文档

```java
StringBuilder xmlStringBuilder = new StringBuilder();
xmlStringBuilder.append("<?xml version="1.0"?>  ");
ByteArrayInputStream input = new ByteArrayInputStream(
   xmlStringBuilder.toString().getBytes("UTF-8"));
Document doc = builder.parse(input);
```

### 提取根元素

```java
Element root = document.getDocumentElement();
```

### 检查属性

```java
//returns specific attribute
getAttribute("attributeName");

//returns a Map (table) of names/values
getAttributes();
```

### 检查子元素

```java
//returns a list of subelements of specified name
getElementsByTagName("subelementName");

//returns a list of all child nodes
getChildNodes();
```

## 演示示例

这是我们需要解析的输入 xml 文件 -

```xml
<?xml version = "1.0"?>
<class>
   <student rollno = "393">
      <firstname>dinkar</firstname>
      <lastname>kad</lastname>
      <nickname>dinkar</nickname>
      <marks>85</marks>
   </student>

   <student rollno = "493">
      <firstname>Vaneet</firstname>
      <lastname>Gupta</lastname>
      <nickname>vinni</nickname>
      <marks>95</marks>
   </student>

   <student rollno = "593">
      <firstname>jasvir</firstname>
      <lastname>singn</lastname>
      <nickname>jazz</nickname>
      <marks>90</marks>
   </student>
</class>
```

### DomParserDemo.java

```java
package com.tutorialspoint.xml;

import java.io.File;
import javax.xml.parsers.DocumentBuilderFactory;
import javax.xml.parsers.DocumentBuilder;
import org.w3c.dom.Document;
import org.w3c.dom.NodeList;
import org.w3c.dom.Node;
import org.w3c.dom.Element;

public class DomParserDemo {

   public static void main(String[] args) {

      try {
         File inputFile = new File("input.txt");
         DocumentBuilderFactory dbFactory = DocumentBuilderFactory.newInstance();
         DocumentBuilder dBuilder = dbFactory.newDocumentBuilder();
         Document doc = dBuilder.parse(inputFile);
         doc.getDocumentElement().normalize();
         System.out.println("Root element :" + doc.getDocumentElement().getNodeName());
         NodeList nList = doc.getElementsByTagName("student");
         System.out.println("----------------------------");

         for (int temp = 0; temp < nList.getLength(); temp++) {
            Node nNode = nList.item(temp);
            System.out.println("\nCurrent Element :" + nNode.getNodeName());

            if (nNode.getNodeType() == Node.ELEMENT_NODE) {
               Element eElement = (Element) nNode;
               System.out.println("Student roll no : " 
                  + eElement.getAttribute("rollno"));
               System.out.println("First Name : " 
                  + eElement
                  .getElementsByTagName("firstname")
                  .item(0)
                  .getTextContent());
               System.out.println("Last Name : " 
                  + eElement
                  .getElementsByTagName("lastname")
                  .item(0)
                  .getTextContent());
               System.out.println("Nick Name : " 
                  + eElement
                  .getElementsByTagName("nickname")
                  .item(0)
                  .getTextContent());
               System.out.println("Marks : " 
                  + eElement
                  .getElementsByTagName("marks")
                  .item(0)
                  .getTextContent());
            }
         }
      } catch (Exception e) {
         e.printStackTrace();
      }
   }
}
```

这将产生以下结果 -

```
Root element :class

Current Element :student
Student roll no : 393
First Name : dinkar
Last Name : kad
Nick Name : dinkar
Marks : 85

Current Element :student
Student roll no : 493
First Name : Vaneet
Last Name : Gupta
Nick Name : vinni
Marks : 95

Current Element :student
Student roll no : 593
First Name : jasvir
Last Name : singn
Nick Name : jazz
Marks : 90
```

# Java DOM 解析器 - 查询 XML 文档

## 演示示例

这是我们需要查询的输入 xml 文件 -

```
<?xml version = "1.0"?>
<cars>
   <supercars company = "Ferrari">
      <carname type = "formula one">Ferarri 101</carname>
      <carname type = "sports car">Ferarri 201</carname>
      <carname type = "sports car">Ferarri 301</carname>
   </supercars>

   <supercars company = "Lamborgini">
      <carname>Lamborgini 001</carname>
      <carname>Lamborgini 002</carname>
      <carname>Lamborgini 003</carname>
   </supercars>

   <luxurycars company = "Benteley">
      <carname>Benteley 1</carname>
      <carname>Benteley 2</carname>
      <carname>Benteley 3</carname>
   </luxurycars>
</cars>
```

### `QueryXmlFileDemo.java`

```
package com.tutorialspoint.xml;

import javax.xml.parsers.DocumentBuilderFactory;
import javax.xml.parsers.DocumentBuilder;
import org.w3c.dom.Document;
import org.w3c.dom.NodeList;
import org.w3c.dom.Node;
import org.w3c.dom.Element;
import java.io.File;

public class QueryXmlFileDemo {

   public static void main(String argv[]) {

      try {
         File inputFile = new File("input.txt");
         DocumentBuilderFactory dbFactory = DocumentBuilderFactory.newInstance();
         DocumentBuilder dBuilder = dbFactory.newDocumentBuilder();
         Document doc = dBuilder.parse(inputFile);
         doc.getDocumentElement().normalize();
         System.out.print("Root element: ");
         System.out.println(doc.getDocumentElement().getNodeName());
         NodeList nList = doc.getElementsByTagName("supercars");
         System.out.println("----------------------------");

         for (int temp = 0; temp < nList.getLength(); temp++) {
            Node nNode = nList.item(temp);
            System.out.println("\nCurrent Element :");
            System.out.print(nNode.getNodeName());

            if (nNode.getNodeType() == Node.ELEMENT_NODE) {
               Element eElement = (Element) nNode;
               System.out.print("company : ");
               System.out.println(eElement.getAttribute("company"));
               NodeList carNameList = eElement.getElementsByTagName("carname");

               for (int count = 0; count < carNameList.getLength(); count++) {
                  Node node1 = carNameList.item(count);

                  if (node1.getNodeType() == node1.ELEMENT_NODE) {
                     Element car = (Element) node1;
                     System.out.print("car name : ");
                     System.out.println(car.getTextContent());
                     System.out.print("car type : ");
                     System.out.println(car.getAttribute("type"));
                  }
               }
            }
         }
      } catch (Exception e) {
         e.printStackTrace();
      }
   }
}
```

这将产生以下结果 -

```
Root element: cars

Current Element :
supercarscompany : Ferrari
car name : Ferarri 101
car type : formula one
car name : Ferarri 201
car type : sports car
car name : Ferarri 301
car type : sports car

Current Element :
supercarscompany : Lamborgini
car name : Lamborgini 001
car type : 
car name : Lamborgini 002
car type : 
car name : Lamborgini 003
car type : 
```

# Java DOM 解析器 - 创建 XML 文档

## 演示示例

这是我们需要创建的 XML -

```
<?xml version = "1.0" encoding = "UTF-8" standalone = "no"?>
<cars>
   <supercars company = "Ferrari">
      <carname type = "formula one">Ferrari 101</carname>
      <carname type = "sports">Ferrari 202</carname>
   </supercars>
</cars>
```

### `CreateXmlFileDemo.java`

[现场演示](http://tpcg.io/vAHxMP)

```
package com.tutorialspoint.xml;

import javax.xml.parsers.DocumentBuilderFactory;
import javax.xml.parsers.DocumentBuilder;
import javax.xml.transform.Transformer;
import javax.xml.transform.TransformerFactory;
import javax.xml.transform.dom.DOMSource;
import javax.xml.transform.stream.StreamResult;
import org.w3c.dom.Attr;
import org.w3c.dom.Document;
import org.w3c.dom.Element;
import java.io.File;

public class CreateXmlFileDemo {

   public static void main(String argv[]) {

      try {
         DocumentBuilderFactory dbFactory =
         DocumentBuilderFactory.newInstance();
         DocumentBuilder dBuilder = dbFactory.newDocumentBuilder();
         Document doc = dBuilder.newDocument();

         // root element
         Element rootElement = doc.createElement("cars");
         doc.appendChild(rootElement);

         // supercars element
         Element supercar = doc.createElement("supercars");
         rootElement.appendChild(supercar);

         // setting attribute to element
         Attr attr = doc.createAttribute("company");
         attr.setValue("Ferrari");
         supercar.setAttributeNode(attr);

         // carname element
         Element carname = doc.createElement("carname");
         Attr attrType = doc.createAttribute("type");
         attrType.setValue("formula one");
         carname.setAttributeNode(attrType);
         carname.appendChild(doc.createTextNode("Ferrari 101"));
         supercar.appendChild(carname);

         Element carname1 = doc.createElement("carname");
         Attr attrType1 = doc.createAttribute("type");
         attrType1.setValue("sports");
         carname1.setAttributeNode(attrType1);
         carname1.appendChild(doc.createTextNode("Ferrari 202"));
         supercar.appendChild(carname1);

         // write the content into xml file
         TransformerFactory transformerFactory = TransformerFactory.newInstance();
         Transformer transformer = transformerFactory.newTransformer();
         DOMSource source = new DOMSource(doc);
         StreamResult result = new StreamResult(new File("C:\\cars.xml"));
         transformer.transform(source, result);

         // Output to console for testing
         StreamResult consoleResult = new StreamResult(System.out);
         transformer.transform(source, consoleResult);
      } catch (Exception e) {
         e.printStackTrace();
      }
   }
}
```

这将产生以下结果 -

```
<?xml version = "1.0" encoding = "UTF-8" standalone = "no"?>

<cars>
   <supercars company = "Ferrari">
      <carname type = "formula one">Ferrari 101</carname>
      <carname type = "sports">Ferrari 202</carname>
   </supercars>
</cars>
```

# Java DOM 解析器 - 修改 XML 文档

## 演示示例

这是我们需要修改的输入 xml 文件 -
```xml
<?xml version = "1.0" encoding = "UTF-8" standalone = "no"?>
<cars>
   <supercars company = "Ferrari">
      <carname type = "formula one">Ferrari 101</carname>
      <carname type = "sports">Ferrari 202</carname>
   </supercars>

   <luxurycars company = "Benteley">
      <carname>Benteley 1</carname>
      <carname>Benteley 2</carname>
      <carname>Benteley 3</carname>
   </luxurycars>
</cars>
```

### 修改`XmlFileDemo.java`
```java
package com.tutorialspoint.xml;

import java.io.File;
import javax.xml.parsers.DocumentBuilder;
import javax.xml.parsers.DocumentBuilderFactory;
import javax.xml.transform.Transformer;
import javax.xml.transform.TransformerFactory;
import javax.xml.transform.dom.DOMSource;
import javax.xml.transform.stream.StreamResult;
import org.w3c.dom.Document;
import org.w3c.dom.Element;
import org.w3c.dom.NamedNodeMap;
import org.w3c.dom.Node;
import org.w3c.dom.NodeList;

public class ModifyXmlFileDemo {

   public static void main(String argv[]) {

      try {
         File inputFile = new File("input.xml");
         DocumentBuilderFactory docFactory = DocumentBuilderFactory.newInstance();
         DocumentBuilder docBuilder = docFactory.newDocumentBuilder();
         Document doc = docBuilder.parse(inputFile);
         Node cars = doc.getFirstChild();
         Node supercar = doc.getElementsByTagName("supercars").item(0);

         // update supercar attribute
         NamedNodeMap attr = supercar.getAttributes();
         Node nodeAttr = attr.getNamedItem("company");
         nodeAttr.setTextContent("Lamborigini");

         // loop the supercar child node
         NodeList list = supercar.getChildNodes();

         for (int temp = 0; temp < list.getLength(); temp++) {
            Node node = list.item(temp);
            if (node.getNodeType() == Node.ELEMENT_NODE) {
               Element eElement = (Element) node;
               if ("carname".equals(eElement.getNodeName())) {
                  if("Ferrari 101".equals(eElement.getTextContent())) {
                     eElement.setTextContent("Lamborigini 001");
                  }
                  if("Ferrari 202".equals(eElement.getTextContent()))
                     eElement.setTextContent("Lamborigini 002");
               }
            }
         }
         NodeList childNodes = cars.getChildNodes();

         for(int count = 0; count < childNodes.getLength(); count++) {
            Node node = childNodes.item(count);

            if("luxurycars".equals(node.getNodeName()))
               cars.removeChild(node);
         }

         // write the content on console
         TransformerFactory transformerFactory = TransformerFactory.newInstance();
         Transformer transformer = transformerFactory.newTransformer();
         DOMSource source = new DOMSource(doc);
         System.out.println("-----------Modified File-----------");
         StreamResult consoleResult = new StreamResult(System.out);
         transformer.transform(source, consoleResult);
      } catch (Exception e) {
         e.printStackTrace();
      }
   }
}
```

这将产生以下结果 -
```
-----------Modified File-----------
<?xml version = "1.0" encoding = "UTF-8" standalone = "no"?>

<cars>
   <supercars company = "Lamborigini">
      <carname type = "formula one">Lamborigini 001</carname>
      <carname type = "sports">Lamborigini 002</carname>
   </supercars>
</cars>
```

# Java `SAX` 解析器 - 概述

`SAX`（`Simple API for XML`）是一种基于事件的 `XML` 文档解析器。与 `DOM` 解析器不同，`SAX` 解析器不创建解析树。`SAX` 是 `XML` 的流式接口，这意味着使用 `SAX` 的应用程序每次都会接收有关正在处理元素和属性的 `XML` 文档的事件通知，从文档的顶部开始，到文档的结束为止。根元素。

*   从上到下读取 `XML` 文档，识别构成格式良好的 `XML` 文档的标记。
*   令牌的处理顺序与它们在文档中出现的顺序相同。
*   向应用程序报告解析器在出现时遇到的标记的性质。
*   应用程序提供必须向解析器注册的“事件”处理程序。
*   识别令牌后，将使用相关信息调用处理程序中的回调方法。

## 何时使用？

您应该在以下情况下使用 `SAX` 解析器：
*   您可以从上到下以线性方式处理 `XML` 文档。
*   该文档没有深度嵌套。
*   您正在处理一个非常大的 `XML` 文档，其 `DOM` 树会消耗太多内存。典型的 `DOM` 实现使用 10 个字节的内存来表示 1 个字节的 `XML`。
*   所要解决的问题只涉及`XML`文档的一部分。
*   解析器一看到数据就可用，因此 `SAX` 非常适合通过流到达的 `XML` 文档。

## `SAX` 的缺点

*   我们无法随机访问 `XML` 文档，因为它是以只进方式处理的。
*   如果您需要跟踪解析器已看到的数据或更改项目的顺序，则必须自行编写代码并存储数据。

## 内容处理器接口

该接口指定 `SAX` 解析器用来通知应用程序它已看到的 `XML` 文档的组件的回调方法。
*   `void startDocument()` - 在文档的开头调用。
*   `void endDocument()` - 在文档末尾调用。
*   `void startElement(String uri, String localName, String qName, Attributes atts)` - 在元素的开头调用。
*   `void endElement(String uri, String localName,String qName)` - 在元素末尾调用。
*   `void characters(char[] ch, int start, int length)` - 遇到字符数据时调用。
*   `void ignorableWhitespace( char[] ch, int start, int length)` - 当存在 `DTD` 且遇到可忽略的空白时调用。
*   `void processingInstruction(String target, String data)` - 当识别处理指令时调用。
*   `void setDocumentLocator(Locator locator)` - 提供可用于识别文档中位置的定位器。
*   `void skippedEntity(String name)` - 当遇到未解析的实体时调用。
*   `void startPrefixMapping(String prefix, String uri)` - 定义新的命名空间映射时调用。
*   `void endPrefixMapping(String prefix)` - 当命名空间定义结束其范围时调用。

## 属性接口

该接口指定处理连接到元素的属性的方法。
*   `int getLength()` - 返回属性的数量。
*   `String getQName(int index)`
*   `String getValue(int index)`
*   `String getValue(String qname)`

# Java `SAX` 解析器 - 解析 `XML` 文档

## 演示示例

这是我们需要解析的输入 `xml` 文件 -
```xml
<?xml version = "1.0"?>
<class>
   <student rollno = "393">
      <firstname>dinkar</firstname>
      <lastname>kad</lastname>
      <nickname>dinkar</nickname>
      <marks>85</marks>
   </student>

   <student rollno = "493">
      <firstname>Vaneet</firstname>
      <lastname>Gupta</lastname>
      <nickname>vinni</nickname>
      <marks>95</marks>
   </student>

   <student rollno = "593">
      <firstname>jasvir</firstname>
      <lastname>singn</lastname>
      <nickname>jazz</nickname>
      <marks>90</marks>
   </student>
</class>
```

### `UserHandler.java`
```java
package com.tutorialspoint.xml;

import org.xml.sax.Attributes;
import org.xml.sax.SAXException;
import org.xml.sax.helpers.DefaultHandler;

public class UserHandler extends DefaultHandler {

   boolean bFirstName = false;
   boolean bLastName = false;
   boolean bNickName = false;
   boolean bMarks = false;

   @Override
   public void startElement(String uri, 
   String localName, String qName, Attributes attributes) throws SAXException {

      if (qName.equalsIgnoreCase("student")) {
         String rollNo = attributes.getValue("rollno");
         System.out.println("Roll No : " + rollNo);
      } else if (qName.equalsIgnoreCase("firstname")) {
         bFirstName = true;
      } else if (qName.equalsIgnoreCase("lastname")) {
         bLastName = true;
      } else if (qName.equalsIgnoreCase("nickname")) {
         bNickName = true;
      }
      else if (qName.equalsIgnoreCase("marks")) {
         bMarks = true;
      }
   }

   @Override
   public void endElement(String uri, 
   String localName, String qName) throws SAXException {
      if (qName.equalsIgnoreCase("student")) {
         System.out.println("End Element :" + qName);
      }
   }

   @Override
   public void characters(char ch[], int start, int length) throws SAXException {

      if (bFirstName) {
         System.out.println("First Name: " 
            + new String(ch, start, length));
         bFirstName = false;
      } else if (bLastName) {
         System.out.println("Last Name: " + new String(ch, start, length));
         bLastName = false;
      } else if (bNickName) {
         System.out.println("Nick Name: " + new String(ch, start, length));
         bNickName = false;
      } else if (bMarks) {
         System.out.println("Marks: " + new String(ch, start, length));
         bMarks = false;
      }
   }
}
```

# Java SAX 解析器 - 查询 XML 文档

## 演示示例

### `SAXParserDemo.java`

```java
package com.tutorialspoint.xml;

import java.io.File;
import javax.xml.parsers.SAXParser;
import javax.xml.parsers.SAXParserFactory;

import org.xml.sax.Attributes;
import org.xml.sax.SAXException;
import org.xml.sax.helpers.DefaultHandler;

public class SAXParserDemo {

   public static void main(String[] args) {

      try {
         File inputFile = new File("input.txt");
         SAXParserFactory factory = SAXParserFactory.newInstance();
         SAXParser saxParser = factory.newSAXParser();
         UserHandler userhandler = new UserHandler();
         saxParser.parse(inputFile, userhandler);     
      } catch (Exception e) {
         e.printStackTrace();
      }
   }   
}

class UserHandler extends DefaultHandler {

   boolean bFirstName = false;
   boolean bLastName = false;
   boolean bNickName = false;
   boolean bMarks = false;

   @Override
   public void startElement(
      String uri, String localName, String qName, Attributes attributes)
      throws SAXException {

      if (qName.equalsIgnoreCase("student")) {
         String rollNo = attributes.getValue("rollno");
         System.out.println("Roll No : " + rollNo);
      } else if (qName.equalsIgnoreCase("firstname")) {
         bFirstName = true;
      } else if (qName.equalsIgnoreCase("lastname")) {
         bLastName = true;
      } else if (qName.equalsIgnoreCase("nickname")) {
         bNickName = true;
      }
      else if (qName.equalsIgnoreCase("marks")) {
         bMarks = true;
      }
   }

   @Override
   public void endElement(String uri, 
      String localName, String qName) throws SAXException {

      if (qName.equalsIgnoreCase("student")) {
         System.out.println("End Element :" + qName);
      }
   }

   @Override
   public void characters(char ch[], int start, int length) throws SAXException {

      if (bFirstName) {
         System.out.println("First Name: " + new String(ch, start, length));
         bFirstName = false;
      } else if (bLastName) {
         System.out.println("Last Name: " + new String(ch, start, length));
         bLastName = false;
      } else if (bNickName) {
         System.out.println("Nick Name: " + new String(ch, start, length));
         bNickName = false;
      } else if (bMarks) {
         System.out.println("Marks: " + new String(ch, start, length));
         bMarks = false;
      }
   }
}
```

这将产生以下结果：

```
Roll No : 393
First Name: dinkar
Last Name: kad
Nick Name: dinkar
Marks: 85
End Element :student
Roll No : 493
First Name: Vaneet
Last Name: Gupta
Nick Name: vinni
Marks: 95
End Element :student
Roll No : 593
First Name: jasvir
Last Name: singn
Nick Name: jazz
Marks: 90
End Element :student
```

这是我们需要查询 `rollno:393` 的输入文本文件：

```xml
<?xml version = "1.0"?>
<class>
   <student rollno = "393">
      <firstname>dinkar</firstname>
      <lastname>kad</lastname>
      <nickname>dinkar</nickname>
      <marks>85</marks>
   </student>

   <student rollno = "493">
      <firstname>Vaneet</firstname>
      <lastname>Gupta</lastname>
      <nickname>vinni</nickname>
      <marks>95</marks>
   </student>

   <student rollno = "593">
      <firstname>jasvir</firstname>
      <lastname>singn</lastname>
      <nickname>jazz</nickname>
      <marks>90</marks>
   </student>
</class>
```

### `UserHandler.java`

```java
package com.tutorialspoint.xml;

import org.xml.sax.Attributes;
import org.xml.sax.SAXException;
import org.xml.sax.helpers.DefaultHandler;

public class UserHandler extends DefaultHandler {

   boolean bFirstName = false;
   boolean bLastName = false;
   boolean bNickName = false;
   boolean bMarks = false;
   String rollNo = null;

   @Override
   public void startElement(
      String uri, String localName, String qName, Attributes attributes)
      throws SAXException {

      if (qName.equalsIgnoreCase("student")) {
         rollNo = attributes.getValue("rollno");
      }
      if(("393").equals(rollNo) && 
         qName.equalsIgnoreCase("student")) {
         System.out.println("Start Element :" + qName);      
      }       
      if (qName.equalsIgnoreCase("firstname")) {
         bFirstName = true;
      } else if (qName.equalsIgnoreCase("lastname")) {
         bLastName = true;
      } else if (qName.equalsIgnoreCase("nickname")) {
         bNickName = true;
      }
      else if (qName.equalsIgnoreCase("marks")) {
         bMarks = true;
      }
   }

   @Override
   public void endElement(
      String uri, String localName, String qName) throws SAXException {

      if (qName.equalsIgnoreCase("student")) {
         if(("393").equals(rollNo) && qName.equalsIgnoreCase("student"))
         System.out.println("End Element :" + qName);
      }
   }

   @Override
   public void characters(char ch[], int start, int length) throws SAXException {

      if (bFirstName && ("393").equals(rollNo)) {
         //age element, set Employee age
         System.out.println("First Name: " + new String(ch, start, length));
         bFirstName = false;
      } else if (bLastName && ("393").equals(rollNo)) {
         System.out.println("Last Name: " + new String(ch, start, length));
         bLastName = false;
      } else if (bNickName && ("393").equals(rollNo)) {
         System.out.println("Nick Name: " + new String(ch, start, length));
         bNickName = false;
      } else if (bMarks && ("393").equals(rollNo)) {
         System.out.println("Marks: " + new String(ch, start, length));
         bMarks = false;
      }
   }
}
```

# SAXQueryDemo.java

```java
package com.tutorialspoint.xml;

import java.io.File;
import javax.xml.parsers.SAXParser;
import javax.xml.parsers.SAXParserFactory;

import org.xml.sax.Attributes;
import org.xml.sax.SAXException;
import org.xml.sax.helpers.DefaultHandler;

public class SAXQueryDemo {

   public static void main(String[] args) {

      try {
         File inputFile = new File("input.txt");
         SAXParserFactory factory = SAXParserFactory.newInstance();
         SAXParser saxParser = factory.newSAXParser();
         UserHandler userhandler = new UserHandler();
         saxParser.parse(inputFile, userhandler);     
      } catch (Exception e) {
         e.printStackTrace();
      }
   }   
}

class UserHandler extends DefaultHandler {

   boolean bFirstName = false;
   boolean bLastName = false;
   boolean bNickName = false;
   boolean bMarks = false;
   String rollNo = null;

   @Override
   public void startElement(String uri, 
      String localName, String qName, Attributes attributes)
      throws SAXException {

      if (qName.equalsIgnoreCase("student")) {
         rollNo = attributes.getValue("rollno");
      }
      if(("393").equals(rollNo) && qName.equalsIgnoreCase("student")) {
         System.out.println("Start Element :" + qName);      
      }       
      if (qName.equalsIgnoreCase("firstname")) {
         bFirstName = true;
      } else if (qName.equalsIgnoreCase("lastname")) {
         bLastName = true;
      } else if (qName.equalsIgnoreCase("nickname")) {
         bNickName = true;
      }
      else if (qName.equalsIgnoreCase("marks")) {
         bMarks = true;
      }
   }

   @Override
   public void endElement(
      String uri, String localName, String qName) throws SAXException {

      if (qName.equalsIgnoreCase("student")) {

         if(("393").equals(rollNo) 
            && qName.equalsIgnoreCase("student"))
            System.out.println("End Element :" + qName);
         }
   }

   @Override
   public void characters(
      char ch[], int start, int length) throws SAXException {

      if (bFirstName && ("393").equals(rollNo)) {
         //age element, set Employee age
         System.out.println("First Name: " + new String(ch, start, length));
         bFirstName = false;
      } else if (bLastName && ("393").equals(rollNo)) {
         System.out.println("Last Name: " + new String(ch, start, length));
         bLastName = false;
      } else if (bNickName && ("393").equals(rollNo)) {
         System.out.println("Nick Name: " + new String(ch, start, length));
         bNickName = false;
      } else if (bMarks && ("393").equals(rollNo)) {
         System.out.println("Marks: " + new String(ch, start, length));
         bMarks = false;
      }
   }
}
```

这将产生以下结果：

```
Start Element :student
First Name: dinkar
Last Name: kad
Nick Name: dinkar
Marks: 85
End Element :student
```

# Java SAX 解析器 - 创建 XML 文档

最好使用 `StAX` 解析器来创建 XML 文档，而不是使用 `SAX` 解析器。请参阅 Java `StAX` 解析器部分以了解相同内容。

# Java SAX 解析器 - 修改 XML 文档

## 演示示例

这是我们需要通过在 `</marks>` 标记末尾附加 `<Result>Pass<Result/>` 来修改的输入 XML 文件。

```xml
<?xml version = "1.0"?>
<class>
   <student rollno = "393">
      <firstname>dinkar</firstname>
      <lastname>kad</lastname>
      <nickname>dinkar</nickname>
      <marks>85</marks>
   </student>

   <student rollno = "493">
      <firstname>Vaneet</firstname>
      <lastname>Gupta</lastname>
      <nickname>vinni</nickname>
      <marks>95</marks>
   </student>

   <student rollno = "593">
      <firstname>jasvir</firstname>
      <lastname>singn</lastname>
      <nickname>jazz</nickname>
      <marks>90</marks>
   </student>
</class>
```

### `SAXModifyDemo.java`

```java
package com.tutorialspoint.xml;

import java.io.*;
import org.xml.sax.*;
import javax.xml.parsers.*;
import org.xml.sax.helpers.DefaultHandler;

public class SAXModifyDemo extends DefaultHandler {
   static String displayText[] = new String[1000];
   static int numberLines = 0;
   static String indentation = "";

   public static void main(String args[]) {

      try {
         File inputFile = new File("input.txt");
         SAXParserFactory factory = 
         SAXParserFactory.newInstance();
         SAXModifyDemo obj = new SAXModifyDemo();
         obj.childLoop(inputFile);
         FileWriter filewriter = new FileWriter("newfile.xml");

         for(int loopIndex = 0; loopIndex < numberLines; loopIndex++) {
            filewriter.write(displayText[loopIndex].toCharArray());
            filewriter.write('\n');
            System.out.println(displayText[loopIndex].toString());
         }
         filewriter.close();
      }
      catch (Exception e) {
         e.printStackTrace(System.err);
      }
   }

   public void childLoop(File input) {
      DefaultHandler handler = this;
      SAXParserFactory factory = SAXParserFactory.newInstance();

      try {
         SAXParser saxParser = factory.newSAXParser();
         saxParser.parse(input, handler);
      } catch (Throwable t) {}
   }

   public void startDocument() {
      displayText[numberLines] = indentation;
      displayText[numberLines] += "<?xml version = \"1.0\" encoding = \""+
         "UTF-8" + "\"?>";
      numberLines++;
   }

   public void processingInstruction(String target, String data) {
      displayText[numberLines] = indentation;
      displayText[numberLines] += "<?";
      displayText[numberLines] += target;

      if (data != null && data.length() > 0) {
         displayText[numberLines] += ' ';
         displayText[numberLines] += data;
      }
      displayText[numberLines] += "?>";
      numberLines++;
   }

   public void startElement(String uri, String localName, String qualifiedName,
      Attributes attributes) {

      displayText[numberLines] = indentation;

      indentation += "    ";

      displayText[numberLines] += '<';
      displayText[numberLines] += qualifiedName;

      if (attributes != null) {
         int numberAttributes = attributes.getLength();

         for (int loopIndex = 0; loopIndex < numberAttributes; loopIndex++) {
            displayText[numberLines] += ' ';
            displayText[numberLines] += attributes.getQName(loopIndex);
            displayText[numberLines] += "=\"";
            displayText[numberLines] += attributes.getValue(loopIndex);
            displayText[numberLines] += '"';
         }
      }
      displayText[numberLines] += '>';
      numberLines++;
   }

   public void characters(char characters[], int start, int length) {
      String characterData = (new String(characters, start, length)).trim();

      if(characterData.indexOf("\n") < 0 && characterData.length() > 0) {
         displayText[numberLines] = indentation;
         displayText[numberLines] += characterData;
         numberLines++;
      }
   }

   public void endElement(String uri, String localName, String qualifiedName) {
      indentation = indentation.substring(0, indentation.length() - 4) ;
      displayText[numberLines] = indentation;
      displayText[numberLines] += "</";
      displayText[numberLines] += qualifiedName;
      displayText[numberLines] += '>';
      numberLines++;

      if (qualifiedName.equals("marks")) {
         startElement("", "Result", "Result", null);
         characters("Pass".toCharArray(), 0, "Pass".length());
         endElement("", "Result", "Result");
      }
   }
}
```

这将产生以下结果 -

```xml
<?xml version = "1.0" encoding = "UTF-8"?>
<class>
   <student rollno = "393">
      <firstname>
         dinkar
      </firstname>
      <lastname>
         kad
      </lastname>
      <nickname>
         dinkar
      </nickname>
      <marks>

      </marks>
      <Result>
         Pass
      </Result>
   </student>
   <student rollno = "493">
      <firstname>
         Vaneet
      </firstname>
      <lastname>
         Gupta
      </lastname>
      <nickname>
         vinni
      </nickname>
      <marks>

      </marks>
      <Result>
         Pass
      </Result>
   </student>
   <student rollno = "593">
      <firstname>
         jasvir
      </firstname>
      <lastname>
         singn
      </lastname>
      <nickname>
         jazz
      </nickname>
      <marks>

      </marks>
      <Result>
         Pass
      </Result>
   </student>
</class>
```

# Java JDOM 解析器 - 概述

JDOM 是一个基于 Java 的开源库，用于解析 XML 文档。它通常是 Java 开发人员友好的 API。它是 Java 优化的，并且使用 Java 集合，例如列表和数组。

JDOM 与 DOM 和 SAX API 一起工作，并结合了两者的优点。它内存占用低，并且速度几乎与 SAX 一样快。

## 环境设置

为了使用 JDOM 解析器，您的应用程序的类路径中应该有 `jdom.jar`。下载[jdom-2.0.5.zip。](http://www.jdom.org/downloads/)

## 何时使用？

您应该在以下情况下使用 JDOM 解析器：

*   您需要了解很多有关 XML 文档的结构的知识。
*   您需要移动 XMl 文档的某些部分（例如，您可能想要对某些元素进行排序）。
*   您需要多次使用 XML 文档中的信息。
*   您是一名 Java 开发人员，想要利用 Java 优化的 XML 解析。

## 你得到什么？

当您使用 JDOM 解析器解析 XML 文档时，您可以灵活地获取包含文档所有元素的树结构，而不会影响应用程序的内存占用量。

JDOM 提供了多种实用函数，您可以使用它们来检查 XML 文档的内容和结构（如果该文档结构良好并且其结构已知）。

## 优点

JDOM 为 Java 开发人员提供了 XML 解析代码的灵活性和易于维护性。它是一个轻量级且快速的 API。

## JDOM 类

JDOM 定义了几个Java类。以下是最常见的类 -

*   `Document` - 表示整个 XML 文档。`Document` 对象通常称为 DOM 树。
*   `Element` - 表示 XML 元素。`Element` 对象具有操作其子元素、文本、属性和命名空间的方法。
*   `Attribute` - 表示元素的属性。`Attribute` 具有获取和设置属性值的方法。它具有父类型和属性类型。
*   `Text` - 表示 XML 标签的文本。
*   `Comment` - 表示 XML 文档中的注释。

## 常见的 JDOM 方法

当您使用 JDOM 时，您会经常使用以下几种方法 -

*   `SAXBuilder.build(xmlSource)()` - 从 xml 源构建 JDOM 文档。
*   `Document.getRootElement()` - 获取 XML 的根元素。
*   `Element.getName()` - 获取 XML 节点的名称。
*   `Element.getChildren()` - 获取元素的所有直接子节点。
*   `Node.getChildren(Name)` - 获取具有给定名称的所有直接子节点。
*   `Node.getChild(Name)` - 获取具有给定名称的第一个子节点。

# Java JDOM 解析器 - 解析 XML 文档

## 使用 JDOM 的步骤

以下是使用 JDOM 解析器解析文档时使用的步骤。

*   导入XML相关的包。
*   创建一个 `SAXBuilder`
*   从文件或流创建文档
*   提取根元素
*   检查属性
*   检查子元素

### 导入XML相关包

```java
import java.io.*;
import java.util.*;
import org.jdom2.*;
```

### 创建文档生成器

```java
SAXBuilder saxBuilder = new SAXBuilder();
```

### 从文件或流创建文档

```java
File inputFile = new File("input.txt");
SAXBuilder saxBuilder = new SAXBuilder();
Document document = saxBuilder.build(inputFile);
```

### 提取根元素

```java
Element classElement = document.getRootElement();
```

### 检查属性

```java
//returns specific attribute
getAttribute("attributeName");
```

### 检查子元素

```java
//returns a list of subelements of specified name
getChildren("subelementName");

//returns a list of all child nodes
getChildren();

//returns first child node
getChild("subelementName");
```

# Java JDOM 解析器

## 演示示例

这是我们需要解析的输入 xml 文件 -

```xml
<?xml version = "1.0"?>
<class>
   <student rollno = "393">
      <firstname>dinkar</firstname>
      <lastname>kad</lastname>
      <nickname>dinkar</nickname>
      <marks>85</marks>
   </student>

   <student rollno = "493">
      <firstname>Vaneet</firstname>
      <lastname>Gupta</lastname>
      <nickname>vinni</nickname>
      <marks>95</marks>
   </student>

   <student rollno = "593">
      <firstname>jasvir</firstname>
      <lastname>singn</lastname>
      <nickname>jazz</nickname>
      <marks>90</marks>
   </student>
</class>
```

### `DomParserDemo.java`

```java
import java.io.File;
import java.io.IOException;
import java.util.List;

import org.jdom2.Attribute;
import org.jdom2.Document;
import org.jdom2.Element;
import org.jdom2.JDOMException;
import org.jdom2.input.SAXBuilder;

public class JDomParserDemo {

   public static void main(String[] args) {

      try {
         File inputFile = new File("input.txt");
         SAXBuilder saxBuilder = new SAXBuilder();
         Document document = saxBuilder.build(inputFile);
         System.out.println("Root element :" + document.getRootElement().getName());
         Element classElement = document.getRootElement();

         List<Element> studentList = classElement.getChildren();
         System.out.println("----------------------------");

         for (int temp = 0; temp < studentList.size(); temp++) {    
            Element student = studentList.get(temp);
            System.out.println("\nCurrent Element :" 
               + student.getName());
            Attribute attribute =  student.getAttribute("rollno");
            System.out.println("Student roll no : " 
               + attribute.getValue() );
            System.out.println("First Name : "
               + student.getChild("firstname").getText());
            System.out.println("Last Name : "
               + student.getChild("lastname").getText());
            System.out.println("Nick Name : "
               + student.getChild("nickname").getText());
            System.out.println("Marks : "
               + student.getChild("marks").getText());
         }
      } catch(JDOMException e) {
         e.printStackTrace();
      } catch(IOException ioe) {
         ioe.printStackTrace();
      }
   }
}
```

这将产生以下结果 -

```
Root element :class

Current Element :student
Student roll no : 393
First Name : dinkar
Last Name : kad
Nick Name : dinkar
Marks : 85

Current Element :student
Student roll no : 493
First Name : Vaneet
Last Name : Gupta
Nick Name : vinni
Marks : 95

Current Element :student
Student roll no : 593
First Name : jasvir
Last Name : singn
Nick Name : jazz
Marks : 90
```

# Java JDOM 解析器 - 查询 XML 文档

## 演示示例

这是我们需要查询的输入 xml 文件 -

```xml
<?xml version = "1.0"?>
<cars>
   <supercars company = "Ferrari">
      <carname type = "formula one">Ferarri 101</carname>
      <carname type = "sports car">Ferarri 201</carname>
      <carname type = "sports car">Ferarri 301</carname>
   </supercars>

   <supercars company = "Lamborgini">
      <carname>Lamborgini 001</carname>
      <carname>Lamborgini 002</carname>
      <carname>Lamborgini 003</carname>
   </supercars>

   <luxurycars company = "Benteley">
      <carname>Benteley 1</carname>
      <carname>Benteley 2</carname>
      <carname>Benteley 3</carname>
   </luxurycars>
</cars>
```

### `QueryXmlFileDemo.java`

```java
import java.io.File;
import java.io.IOException;
import java.util.List;

import org.jdom2.Attribute;
import org.jdom2.Document;
import org.jdom2.Element;
import org.jdom2.JDOMException;
import org.jdom2.input.SAXBuilder;

public class QueryXmlFileDemo {

   public static void main(String[] args) {

      try {
         File inputFile = new File("input.txt");
         SAXBuilder saxBuilder = new SAXBuilder();
         Document document = saxBuilder.build(inputFile);
         System.out.println("Root element :" + document.getRootElement().getName());
         Element classElement = document.getRootElement();

         List<Element> supercarList = classElement.getChildren("supercars");
         System.out.println("----------------------------");

         for (int temp = 0; temp < supercarList.size(); temp++) {    
            Element supercarElement = supercarList.get(temp);
            System.out.println("\nCurrent Element :" + supercarElement.getName());
            Attribute attribute = supercarElement.getAttribute("company");
            System.out.println("company : " + attribute.getValue() );
            List<Element> carNameList = supercarElement.getChildren("carname");

            for (int count = 0; count < carNameList.size(); count++) {	 
               Element carElement = carNameList.get(count);
               System.out.print("car name : ");
               System.out.println(carElement.getText());
               System.out.print("car type : ");
               Attribute typeAttribute = carElement.getAttribute("type");

               if(typeAttribute != null)
                  System.out.println(typeAttribute.getValue());
               else {
                  System.out.println("");
               }
            }
         }
      } catch(JDOMException e) {
         e.printStackTrace();
      } catch(IOException ioe) {
         ioe.printStackTrace();
      }
   }
}
```

这将产生以下结果 -

```
Root element :cars

Current Element :supercars
company : Ferrari
car name : Ferarri 101
car type : formula one
car name : Ferarri 201
car type : sports car
car name : Ferarri 301
car type : sports car

Current Element :supercars
company : Lamborgini
car name : Lamborgini 001
car type : 
car name : Lamborgini 002
car type : 
car name : Lamborgini 003
car type : 
```

# Java JDOM 解析器 - 创建 XML 文档

## 演示示例

这是我们需要创建的 XML 文件 -

```xml
<?xml version = "1.0" encoding = "UTF-8"?>
<cars>
   <supercars company = "Ferrari">
      <carname type = "formula one">Ferrari 101</carname>
      <carname type = "sports">Ferrari 202</carname>
   </supercars>
</cars>
```

### `CreateXmlFileDemo.java`

```java
import java.io.IOException;

import org.jdom2.Attribute;
import org.jdom2.Document;
import org.jdom2.Element;
import org.jdom2.output.Format;
import org.jdom2.output.XMLOutputter;

public class CreateXmlFileDemo {

   public static void main(String[] args) {

      try{
         //root element
         Element carsElement = new Element("cars");
         Document doc = new Document(carsElement);

         //supercars element
         Element supercarElement = new Element("supercars");
         supercarElement.setAttribute(new Attribute("company","Ferrari"));

         //supercars element
         Element carElement1 = new Element("carname");
         carElement1.setAttribute(new Attribute("type","formula one"));
         carElement1.setText("Ferrari 101");

         Element carElement2 = new Element("carname");
         carElement2.setAttribute(new Attribute("type","sports"));
         carElement2.setText("Ferrari 202");

         supercarElement.addContent(carElement1);
         supercarElement.addContent(carElement2);

         doc.getRootElement().addContent(supercarElement);

         XMLOutputter xmlOutput = new XMLOutputter();

         // display ml
         xmlOutput.setFormat(Format.getPrettyFormat());
         xmlOutput.output(doc, System.out); 
      } catch(IOException e) {
         e.printStackTrace();
      }
   }
}
```

这将产生以下结果 -

```xml
<?xml version = "1.0" encoding = "UTF-8"?>
<cars>
   <supercars company = "Ferrari">
      <carname type = "formula one">Ferrari 101</carname>
      <carname type = "sports">Ferrari 202</carname>
   </supercars>
</cars>
```

# Java JDOM 解析器 - 修改 XML 文档

# 演示示例

这是我们需要修改的输入文本文件 -

```
<?xml version = "1.0" encoding = "UTF-8" standalone = "no"?>
<cars>
   <supercars company = "Ferrari">
      <carname type = "formula one">Ferrari 101</carname>
      <carname type = "sports">Ferrari 202</carname>
   </supercars>

   <luxurycars company = "Benteley">
      <carname>Benteley 1</carname>
      <carname>Benteley 2</carname>
      <carname>Benteley 3</carname>
   </luxurycars>
</cars>
```

## 修改`XmlFileDemo.java`

```
import java.io.File;
import java.io.IOException;
import java.util.List;

import org.jdom2.Attribute;
import org.jdom2.Document;
import org.jdom2.Element;
import org.jdom2.JDOMException;
import org.jdom2.input.SAXBuilder;
import org.jdom2.output.Format;
import org.jdom2.output.XMLOutputter;

public class ModifyXMLFileDemo {

   public static void main(String[] args) {

      try {
         File inputFile = new File("input.txt");
         SAXBuilder saxBuilder = new SAXBuilder();
         Document document = saxBuilder.build(inputFile);
         Element rootElement = document.getRootElement();

         //get first supercar
         Element supercarElement = rootElement.getChild("supercars");

         // update supercar attribute
         Attribute attribute = supercarElement.getAttribute("company");
         attribute.setValue("Lamborigini");

         // loop the supercar child node
         List<Element> list = supercarElement.getChildren();

         for (int temp = 0; temp < list.size(); temp++) {
            Element carElement = list.get(temp);

            if("Ferrari 101".equals(carElement.getText())) {
               carElement.setText("Lamborigini 001");
            }
            if("Ferrari 202".equals(carElement.getText())) {
               carElement.setText("Lamborigini 002");
            }
         }

         //get all supercars element
         List<Element> supercarslist = rootElement.getChildren();

         for (int temp = 0; temp < supercarslist.size(); temp++) {
            Element tempElement = supercarslist.get(temp);

            if("luxurycars".equals(tempElement.getName())) {
               rootElement.removeContent(tempElement);
            }        	 
         }

         XMLOutputter xmlOutput = new XMLOutputter();

         // display xml
         xmlOutput.setFormat(Format.getPrettyFormat());
         xmlOutput.output(document, System.out); 
      } catch (JDOMException e) {
         e.printStackTrace();
      } catch (IOException e) {
         e.printStackTrace();
      }
   }
}
```

这将产生以下结果 -

```
<?xml version = "1.0" encoding = "UTF-8"?>
<cars>
   <supercars company = "Lamborigini">
      <carname type = "formula one">Lamborigini 001</carname>
      <carname type = "sports">Lamborigini 002</carname>
   </supercars>
</cars>
```

# Java StAX 解析器 - 概述

StAX 是一个基于 Java 的 API，用于以与 SAX 解析器类似的方式解析 XML 文档。但这两个 API 之间有两个主要区别 -

*   StAX 是 PULL API，而 SAX 是 PUSH API。这意味着对于 StAX 解析器，客户端应用程序需要在需要时要求 StAX 解析器从 XML 中获取信息。但对于 SAX 解析器，当 SAX 解析器通知客户端应用程序信息可用时，客户端应用程序需要获取信息。
*   StAX API 可以读取和写入 XML 文档。使用 SAX API，只能读取 XML 文件。

## 环境设置

为了使用 StAX 解析器，您的应用程序的类路径中应该有 `stax.jar`。

以下是 StAX API 的功能 -

*   从上到下读取 XML 文档，识别构成格式良好的 XML 文档的标记。
*   令牌的处理顺序与它们在文档中出现的顺序相同。
*   向应用程序报告解析器在出现时遇到的标记的性质。
*   应用程序提供了一个“事件”读取器，它充当迭代器并迭代事件以获取所需的信息。另一种可用的读取器是“光标”，它充当指向 XML 节点的指针。
*   识别事件后，可以从事件对象中检索 XML 元素并进行进一步处理。

## 何时使用？

您应该在以下情况下使用 StAX 解析器：

*   您可以从上到下以线性方式处理 XML 文档。
*   该文档没有深度嵌套。
*   您正在处理一个非常大的 XML 文档，其 DOM 树会消耗太多内存。典型的 DOM 实现使用 10 个字节的内存来表示 1 个字节的 XML。
*   所要解决的问题只涉及 XML 文档的一部分。
*   解析器一看到数据就可用，因此 StAX 非常适合通过流到达的 XML 文档。

## SAX 的缺点

*   我们无法随机访问 XML 文档，因为它是以只进方式处理的。
*   如果您需要跟踪解析器已看到的数据或解析器更改了项目顺序的位置，那么您必须自行编写代码并存储数据。

## `XMLEventReader` 类

此类提供事件迭代器，可用于迭代解析 XML 文档时发生的事件。

*   `StartElement asStartElement()` - 用于检索元素的值和属性。
*   `EndElement asEndElement()` - 在元素末尾调用。
*   `Characters asCharacters()` - 用于获取字符数据。