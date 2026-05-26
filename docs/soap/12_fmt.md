# SOAP Resources

REST（Representational State Transfer）是一种软件架构风格，用于构建可通过URL访问和操作资源的Web服务。每个资源都有唯一的URL标识，客户端使用HTTP方法（如`GET`、`POST`、`PUT`、`DELETE`）对资源进行操作。RESTful服务通常使用JSON或XML格式传输数据，具有无状态、可缓存等特点，广泛应用于现代Web API设计。

SOAP（Simple Object Access Protocol）是一种基于XML的协议，用于在网络环境中交换结构化信息。它定义了一套严格的通信规范，支持通过HTTP、SMTP等传输协议进行消息传递。SOAP消息包含信封（`Envelope`）、头（`Header`）和体（`Body`）三个主要部分，适用于企业级Web服务、金融交易等对安全性和可靠性要求较高的场景。

## 服务端点

以下是两种常见服务的端点地址：

- **REST 服务**：`/products`
- **SOAP 服务**：`/services/ProductService`

### REST 服务操作示例

- 获取所有产品：
  ```
  GET /products
  ```
  返回JSON格式：
  ```json
  [
    { "id": 1, "name": "Laptop", "price": 999.99 },
    { "id": 2, "name": "Smartphone", "price": 499.99 }
  ]
  ```

- 添加新产品：
  ```
  POST /products
  ```
  请求体示例：
  ```json
  {
    "name": "Tablet",
    "price": 299.99
  }
  ```

### SOAP 服务操作示例

SOAP请求信封示例：
```xml
<soap:Envelope xmlns:soap="http://schemas.xmlsoap.org/soap/envelope/"
               xmlns:prod="http://example.com/products">
  <soap:Body>
    <prod:GetProduct>
      <prod:ProductID>1</prod:ProductID>
    </prod:GetProduct>
  </soap:Body>
</soap:Envelope>
```

响应示例：
```xml
<soap:Envelope xmlns:soap="http://schemas.xmlsoap.org/soap/envelope/"
               xmlns:prod="http://example.com/products">
  <soap:Body>
    <prod:GetProductResponse>
      <prod:Product>
        <prod:ID>1</prod:ID>
        <prod:Name>Laptop</prod:Name>
        <prod:Price>999.99</prod:Price>
      </prod:Product>
    </prod:GetProductResponse>
  </soap:Body>
</soap:Envelope>
```