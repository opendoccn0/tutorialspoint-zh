# Apache Storm - 应用程序

Apache Storm 框架支持当今许多最好的工业应用程序。我们将在本章中对 Storm 的一些最著名的应用程序进行非常简短的概述。

## 克鲁特

`Klout` 是一个应用程序，它使用社交媒体分析通过`Klout Score`（1 到 100 之间的数值）根据在线社交影响力对用户进行排名。`Klout`使用 `Apache Storm` 的内置 `Trident` 抽象来创建流数据的复杂拓扑。

## 天气频道

`Weather Channel` 使用 `Storm` 拓扑来获取天气数据。它与 `Twitter` 合作，在 `Twitter` 和移动应用程序上提供天气信息广告。`OpenSignal`是一家专门从事无线覆盖测绘的公司。`StormTag`和`WeatherSignal`是 `OpenSignal` 创建的基于天气的项目。`StormTag` 是一个连接到钥匙链的蓝牙气象站。设备收集的天气数据被发送到 `WeatherSignal` 应用程序和 `OpenSignal` 服务器。

## 电信行业

电信提供商每秒处理数百万个电话。他们对掉线和音质差进行取证。呼叫详细记录以每秒数百万的速度流入，`Apache Storm` 会实时处理这些记录并识别任何令人不安的模式。风暴分析可用于不断提高通话质量。