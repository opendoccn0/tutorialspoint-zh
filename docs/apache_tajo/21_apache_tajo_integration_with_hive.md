# Apache Tajo - 与 Hive 集成

* * *

Tajo 支持 HiveCatalogStore 与 Apache Hive 集成。这种集成允许 Tajo 访问 Apache Hive 中的表。

## 设置环境变量

将以下更改添加到“conf/tajo-env.sh”文件中。

```
$ vi conf/tajo-env.sh  
export HIVE_HOME = /path/to/hive

```

包含 Hive 路径后，Tajo 会将 Hive 库文件设置为类路径。

## 目录配置

将以下更改添加到“conf/catalog-site.xml”文件中。

```
$ vi conf/catalog-site.xml  
<property> 
   <name>tajo.catalog.store.class</name> 
   <value>org.apache.tajo.catalog.store.HiveCatalogStore</value> 
</property>

```

配置 HiveCatalogStore 后，您可以在 Tajo 中访问 Hive 的表。