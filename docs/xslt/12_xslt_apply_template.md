# XSLT <应用模板>

* * *

<xsl:apply-template> 标记指示 XSLT 处理器根据每个选定节点的类型和上下文查找要应用的适当模板。

## 宣言

**以下是<xsl:apply-template>**元素的语法声明。

```
<xsl:apply-template 
   select = Expression 
   mode = QName > 
</xsl:apply-template> 

```

## 属性

| 先生编号 | 名称和描述 |
| 1 | **选择**用于处理由 XPath 表达式选择的节点，而不是处理所有子节点。 |
| 2 | **模式**允许多次处理由其限定名称指定的元素，每次都会产生不同的结果。 |

## 元素

| 出现次数 | 无限 |
| **父元素** | xsl：属性、xsl：注释、xsl：复制、xsl：元素、xsl：后备、xsl：foreach、xsl：if、xsl：消息、xsl：否则、xsl：参数、xsl：处理指令、xsl：模板、xsl：变量、xsl:when、xsl:with-param、输出​​元素 |
| **子元素** | xsl：排序，xsl：带参数 |

## 演示示例

此示例通过迭代每个学生来创建一个 <student> 元素及其属性**rollno**及其子元素 <firstname>、<lastname>、<nickname> 和 <marks>的列表。

**学生.xml**

```
<?xml version = "1.0"?> 
<?xml-stylesheet type = "text/xsl" href = "students.xsl"?> 
<class> 
   <student rollno = "393"> 
      <firstname>Dinkar</firstname> 
      <lastname>Kad</lastname> 
      <nickname>Dinkar</nickname> 
      <marks>85</marks> 
   </student> 
   <student rollno = "493"> 
      <firstname>Vaneet</firstname> 
      <lastname>Gupta</lastname> 
      <nickname>Vinni</nickname> 
      <marks>95</marks> 
   </student> 
   <student rollno = "593"> 
      <firstname>Jasvir</firstname> 
      <lastname>Singh</lastname> 
      <nickname>Jazz</nickname> 
      <marks>90</marks> 
   </student> 
</class>

```

**学生.xsl**

```
<?xml version = "1.0" encoding = "UTF-8"?> 
<xsl:stylesheet version = "1.0" 
   xmlns:xsl = "http://www.w3.org/1999/XSL/Transform">   
   <xsl:template match = "/"> 
      <html> 
         <body> 
            <h2>Students</h2> 
            <xsl:apply-templates select = "class/student" /> 
         </body> 
      </html> 
   </xsl:template>  

   <xsl:template match = "class/student"> 
      <xsl:apply-templates select = "@rollno" /> 
      <xsl:apply-templates select = "firstname" /> 
      <xsl:apply-templates select = "lastname" /> 
      <xsl:apply-templates select = "nickname" /> 
      <xsl:apply-templates select = "marks" /> 
      <br /> 
   </xsl:template>  

   <xsl:template match = "@rollno"> 
      <span style = "font-size = 22px;"> 
         <xsl:value-of select = "." /> 
      </span> 
      <br /> 
   </xsl:template>  

   <xsl:template match = "firstname"> 
      First Name:<span style = "color:blue;"> 
         <xsl:value-of select = "." /> 
      </span> 
      <br /> 
   </xsl:template>  

   <xsl:template match = "lastname"> 
      Last Name:<span style = "color:green;"> 
         <xsl:value-of select = "." /> 
      </span> 
      <br /> 
   </xsl:template>  

   <xsl:template match = "nickname"> 
      Nick Name:<span style = "color:red;"> 
         <xsl:value-of select = "." /> 
      </span> 
      <br /> 
   </xsl:template>  

   <xsl:template match = "marks"> 
      Marks:<span style = "color:gray;"> 
         <xsl:value-of select = "." /> 
      </span> 
      <br /> 
   </xsl:template>  

</xsl:stylesheet>

```

## 输出

![格式化应用模板输出](img/d7907c03e1e294b8fc99a677f27b8936.png)