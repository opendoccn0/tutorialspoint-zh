# Cassandra - 引用的 Api

本章涵盖了 Cassandra 中的所有重要类。

## 簇

该类是驱动程序的主要入口点。它属于`com.datastax.driver.core`包。

### 方法

| S. 编号 | 方法和说明 |
| :--- | :--- |
| **1** | `会话连接()` 它在当前集群上创建一个新会话并对其进行初始化。 |
| **2** | `无效关闭()` 用于关闭集群实例。 |
| **3** | `static Cluster.Builder 构建器()` 它用于创建新的 `Cluster.Builder` 实例。 |

## 集群生成器

该类用于实例化 `Cluster.Builder` 类。

### 方法

| S. 否 | 方法和说明 |
| :--- | :--- |
| **1** | `Cluster.Builder addContactPoint(String 地址)` 此方法将接触点添加到集群中。 |
| **2** | `集群构建()` 此方法使用给定的接触点构建集群。 |

## 会议

该接口保存与 Cassandra 集群的连接。使用此接口，您可以执行 `CQL` 查询。它属于 `com.datastax.driver.core` 包。

### 方法

| S. 编号 | 方法和说明 |
| :--- | :--- |
| **1** | `无效关闭()` 该方法用于关闭当前会话实例。 |
| **2** | `ResultSet 执行(Statement 语句)` 该方法用于执行查询。它需要一个声明对象。 |
| **3** | `ResultSet 执行(String 查询)` 该方法用于执行查询。它需要 String 对象形式的查询。 |
| **4** | `PreparedStatement 准备(RegularStatement 语句)` 此方法准备所提供的查询。查询将以声明的形式提供。 |
| **5** | `PreparedStatement 准备(String 查询)` 此方法准备所提供的查询。查询将以字符串的形式提供。 |