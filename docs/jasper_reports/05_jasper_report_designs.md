# JasperReports - 设计

* * *

JasperReport 中的 JRXML 模板（或 JRXML 文件）是标准 XML 文件，扩展名为 .jrxml。所有 JRXML 文件都包含标签 <jasperReport> 作为根元素。这又包含许多子元素（所有这些都是可选的）。JasperReport框架可以处理不同类型的数据源。在本教程中，我们将展示如何仅通过将 Java 数据对象集合（使用 Java bean）传递给 JasperReport 引擎来生成基本报告。最终报告应显示人员名单，其类别包括姓名和国家/地区。

本章涵盖以下步骤来描述如何设计 JasperReport -

*   创建 JRXML 报告模板和。
*   预览 XML 报告模板。

## 创建 JRXML 报告模板

使用文本编辑器创建 JRXML 文件，即**jasper_report_template.jrxml** ，并根据我们的环境设置将此文件保存在*C:\tools\jasperreports-5.0.1\test中。*

```
<?xml version = "1.0" encoding = "UTF-8"?>
<!DOCTYPE jasperReport PUBLIC "//JasperReports//DTD Report Design//EN"
   "http://jasperreports.sourceforge.net/dtds/jasperreport.dtd">

<jasperReport xmlns = "http://jasperreports.sourceforge.net/jasperreports"
   xmlns:xsi = "http://www.w3.org/2001/XMLSchema-instance"
   xsi:schemaLocation = "http://jasperreports.sourceforge.net/jasperreports
   http://jasperreports.sourceforge.net/xsd/jasperreport.xsd"
   name = "jasper_report_template" language = "groovy" pageWidth = "595"
   pageHeight = "842" columnWidth = "555" leftMargin = "20" rightMargin = "20"
   topMargin = "20" bottomMargin = "20">

   <queryString>
      <![CDATA[]]>
   </queryString>

   <field name = "country" class = "java.lang.String">
      <fieldDescription><![CDATA[country]]></fieldDescription>
   </field>

   <field name = "name" class = "java.lang.String">
      <fieldDescription><![CDATA[name]]></fieldDescription>
   </field>

   <columnHeader>
      <band height = "23">

         <staticText>
            <reportElement mode = "Opaque" x = "0" y = "3" width = "535" 
               height = "15" backcolor = "#70A9A9" />

            <box>
               <bottomPen lineWidth = "1.0" lineColor = "#CCCCCC" />
            </box>

            <textElement />
            <text><![CDATA[]]> </text>
         </staticText>

         <staticText>
            <reportElement x = "414" y = "3" width = "121" height = "15" />

            <textElement textAlignment = "Center" verticalAlignment = "Middle">
               <font isBold = "true" />
            </textElement>

            <text><![CDATA[Country]]></text>
         </staticText>

         <staticText>
            <reportElement x = "0" y = "3" width = "136" height = "15" />

            <textElement textAlignment = "Center" verticalAlignment = "Middle">
               <font isBold = "true" />
            </textElement>

            <text><![CDATA[Name]]></text>
         </staticText>

      </band>
   </columnHeader>

    <detail>
      <band height = "16">

         <staticText>
            <reportElement mode = "Opaque" x = "0" y = "0" width = "535" 
               height = "14" backcolor = "#E5ECF9" />

            <box>
               <bottomPen lineWidth = "0.25" lineColor = "#CCCCCC" />
            </box>

            <textElement />
            <text><![CDATA[]]> </text>
         </staticText>

         <textField>
            <reportElement x = "414" y = "0" width = "121" height = "15" />

            <textElement textAlignment = "Center" verticalAlignment = "Middle">
               <font size = "9" />
            </textElement>

            <textFieldExpression class = "java.lang.String">
               <![CDATA[$F{country}]]>
            </textFieldExpression>
         </textField>

         <textField>
            <reportElement x = "0" y = "0" width = "136" height = "15" />
            <textElement textAlignment = "Center" verticalAlignment = "Middle" />

            <textFieldExpression class = "java.lang.String">
               <![CDATA[$F{name}]]>
            </textFieldExpression>
         </textField>

      </band>
   </detail>

</jasperReport>

```

以下是上述报告模板中主要字段的详细信息 -

*   <queryString> - 这是空的（因为我们通过 Java Bean 传递数据）。通常包含 SQL 语句，用于检索报告结果。

*   <field name> - 此元素用于将数据源或查询中的数据映射到报告模板中。**名称**在报告正文中重复使用并且区分大小写。

*   <fieldDescription> - 此元素将字段名称与 XML 文件中的相应元素进行映射。

*   <staticText> - 这定义了不依赖于任何数据源、变量、参数或报告表达式的静态文本。

*   <textFieldExpression> - 这定义了结果字段的外观。

*   $F{country} - 这是一个变量，包含结果值，标签 <field name> 中的预定义字段。

*   <band> - 带包含显示在报告中的数据。

报告设计完成后，将其保存在 C:\ 目录中。

## 预览 XML 报告模板

JasperReports JAR 文件中有一个实用程序*net.sf.jasperreports.view.JasperDesignViewer*，它有助于预览报表设计，而无需编译或填充它。该实用程序是一个独立的 Java 应用程序，因此可以使用 ANT 执行。

让我们编写一个 ANT 目标**viewDesignXML**来查看 JRXML。因此，让我们在 C:\tools\jasperreports-5.0.1\test 目录下创建并保存**build.xml**（应放置在与 JRXML 相同的目录中）。这是 build.xml 文件 -

```
<?xml version = "1.0" encoding = "UTF-8"?>
<project name = "JasperReportTest" default = "viewDesignXML" basedir = ".">

   <import file = "baseBuild.xml" />
   <target name = "viewDesignXML" description = "Design viewer is 
      launched to preview the JXML report design.">

      <java classname = "net.sf.jasperreports.view.JasperDesignViewer" fork = "true">
         <arg value = "-XML" />
         <arg value = "-F${file.name}.jrxml" />
         <classpath refid = "classpath" />
      </java>
   </target>

</project>

```

接下来，让我们打开命令提示符并转到放置 build.xml 的目录。执行命令**ant**（因为viewDesignXML是默认目标）。输出如下 -

```
C:\tools\jasperreports-5.0.1\test>ant
Buildfile: C:\tools\jasperreports-5.0.1\test\build.xml

viewDesignXML:
[java] log4j:WARN No appenders could be found for logger
(net.sf.jasperreports.engine.xml.JRXmlDigesterFactory).
[java] log4j:WARN Please initialize the log4j system properly.

```

Log4j 警告可以忽略，并且作为上述执行的结果，将打开一个标有“JasperDesignViewer”的窗口，显示我们的报告模板预览。

![贾斯珀设计查看器](img/ddd99bc234032bdf660dbf89efb03507.png)

正如我们所看到的，仅显示用于获取数据的报表表达式，因为 JasperDesignViewer 无法访问实际的数据源或报表参数。通过关闭窗口或在命令行窗口中按 Ctrl-c 来终止 JasperDesignViewer。