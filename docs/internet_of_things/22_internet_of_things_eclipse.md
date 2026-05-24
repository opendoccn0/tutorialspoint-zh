# 物联网 - Eclipse

* * *

Eclipse IoT 是一个由实体（行业和学术界）组成的生态系统，它们共同努力为完全基于开源技术的物联网创建基础。他们的重点仍然是开发物联网标准技术的开源实现；创建用于物联网解决方案的开源框架和服务；以及为物联网开发人员开发工具。

![物联网日蚀](img/ba07cc9a1f324fcc7a5bd531c66b80bb.png)

## 智能家居项目

SmartHome 是 Eclipse IoT 的主要服务之一。它的目标是创建一个构建智能家居解决方案的框架，其重点仍然是异构环境，即各种协议和标准集成。

SmartHome提供统一的设备和信息接入，方便设备之间的交互。它由能够部署在 OSGi 运行时中的 OSGi 捆绑包组成，其中 OSGi 服务定义为扩展点。

OSGi 包是 Java 类组和其他资源，其中还包括详细的清单文件。清单包含有关文件内容、增强类Behave所需的服务以及作为组件的聚合的性质的信息。查看下面的清单示例 -

```
Bundle-Name : Hi Everyone                        // Bundle Name 
Bundle-SymbolicName : xyz.xyz.hievery1           // Header specifying an identifier 
Bundle-Description : A Hi Everyone bundle        // Functionality description 
Bundle-ManifestVersion : 2                       // OSGi specification 
Bundle-Version : 1.0.0                           // Version number of bundle 
Bundle-Activator : xyz.xyz.Activator             // Class invoked on bundle activation 
Export-Package : xyz.xyz.helloworld;version = "1.0.0" // Java packages available externally 
Import-Package : org.osgi.framework;version = "1.3.0"   // Java packages needed from 
// external source 

```

## 日蚀SCADA

Eclipse SCADA 是另一项主要的 Eclipse IoT 服务，提供了一种将各种工业仪器连接到共享通信系统的方法。它还对数据进行后处理并将数据可视化发送给操作员。它使用具有通信服务、监控系统、存档和数据可视化功能的 SCADA 系统。

![日蚀SCADA](img/179fe79ad6548ed0a7fd95a7b0e6d5c3.png)

它旨在成为一个完整、最先进的开源 SCADA 系统，用于开发定制解决方案。其支持的技术和工具包括 shell 应用程序、JDBC、Modbus TCP 和 RTU、Simatic S7 PLC、OPC 和 SNMP。