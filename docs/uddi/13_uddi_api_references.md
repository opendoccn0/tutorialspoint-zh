# UDDI - API 快速参考

* * *

以下是 UDDI 查询 API 和 UDDI 发布 API 的完整参考。

## UDDI 查询 API

| API名称 | 描述 | V1.0 | V2.0 |
| [查找绑定](/uddi/find_binding.htm) | 搜索与指定服务关联的模板绑定。 | 是 | 是 |
| [查找业务](/uddi/find_business.htm) | 搜索符合指定条件的企业。 | 是 | 是 |
| [查找相关企业](/uddi/find_relatedBusinesses.htm) | 发现通过 uddi-org:relationships 模型关联的业务。 |  | 是 |
| [查找服务](/uddi/find_service.htm) | 搜索与指定企业关联的服务。 | 是 | 是 |
| [查找模型](/uddi/find_tModel.htm) | 搜索与指定条件匹配的 tModel 记录。 | 是 | 是 |
| [获取绑定详细信息](/uddi/get_bindingDetail.htm) | 检索每个指定的绑定密钥的完整绑定模板。 | 是 | 是 |
| [获取业务详细信息](/uddi/get_businessDetail.htm) | 检索每个指定的businessKey 的完整businessEntity。 | 是 | 是 |
| [获取业务详细信息Ext](/uddi/get_businessDetailExt.htm) | 检索每个指定的businessKey 的扩展businessEntity。 | 是 | 是 |
| [获取服务详细信息](/uddi/get_serviceDetail.htm) | 检索每个指定 serviceKey 的businessService 记录。 | 是 | 是 |
| [获取模型详细信息](/uddi/get_tModelDetail.htm) | 检索每个指定 tModelKey 的 tModel 记录。 | 是 | 是 |

## UDDI 发布 API

| API名称 | 描述 | V1.0 | V2.0 |
| [获取authToken](/uddi/get_authToken.htm) | 检索授权令牌。所有发布者接口操作都要求随请求提交有效的授权令牌。 | 是 | 是 |
| [丢弃_authToken](/uddi/discard_authToken.htm) | 告诉 UDDI 注册中心不再接受给定的授权令牌。此步骤相当于退出系统。 | 是 | 是 |
| [保存业务](/uddi/save_business.htm) | 创建或更新 UDDI 注册表中包含的业务实体信息。 | 是 | 是 |
| [保存服务](/uddi/save_service.htm) | 创建或更新有关业务实体提供的 Web 服务的信息。 | 是 | 是 |
| [保存绑定](/uddi/save_binding.htm) | 创建或更新有关 Web 服务实施的技术信息。 | 是 | 是 |
| [保存模型](/uddi/save_tModel.htm) | 创建或更新由 UDDI 注册中心管理的抽象概念的注册。 | 是 | 是 |
| [删除_业务](/uddi/delete_business.htm) | 从 UDDI 注册表中完全删除给定的业务实体。 | 是 | 是 |
| [删除服务](/uddi/delete_service.htm) | 从 UDDI 注册表中完全删除给定的 Web 服务。 | 是 | 是 |
| [删除绑定](/uddi/delete_binding.htm) | 从 UDDI 注册表中删除给定的 Web 服务技术详细信息。 | 是 | 是 |
| [删除_t模型](/uddi/delete_tModel.htm) | 从 UDDI 注册表中删除指定的 tModel。 | 是 | 是 |
| [获取注册信息](/uddi/get_registeredInfo.htm) | 返回 UDDI 注册中心当前为用户跟踪的所有内容的摘要，包括所有业务、所有服务和所有 tModel。 | 是 | 是 |
| [set_publisher断言](/uddi/set_publisherAssertions.htm) | 管理与单个发布者帐户关联的所有跟踪关系断言。 |  | 是 |
| [add_publisher断言](/uddi/add_publisherAssertions.htm) | 导致将一个或多个publisherAssertions 添加到单个发布者的断言集合中。 |  | 是 |
| [删除_publisher断言](/uddi/delete_publisherAssertions.htm) | 导致从发布者的断言集合中删除一个或多个publisherAssertion 元素。 |  | 是 |
| [get_assertionStatusReport](/uddi/get_assertionStatusReport.htm) | 提供管理支持，以确定当前和未决的发布者声明的状态，这些声明涉及由单个发布者帐户管理的任何商业注册。 |  | 是 |
| [获取发布者断言](/uddi/get_publisherAssertions.htm) | 获取与单个发布者帐户关联的完整发布者断言集。 |  | 是 |

## 错误码参考

A complete reference of error codes returned by UDDI APIs is as given −

[Error Codes](/uddi/uddi_error_codes.htm)