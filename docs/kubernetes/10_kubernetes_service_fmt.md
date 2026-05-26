# Kubernetes-服务

服务可以定义为 Pod 的逻辑集。它可以被定义为 Pod 顶部的抽象，它提供可以访问 Pod 的单个 IP 地址和 DNS 名称。通过 `Service`，管理负载均衡配置变得非常容易。它可以帮助 Pod 轻松扩展。

服务是 Kubernetes 中的 REST 对象，其定义可以发布到 Kubernetes master 上的 Kubernetes `apiServer` 以创建新实例。

## 不带选择器的服务

```yaml
apiVersion: v1
kind: Service
metadata:
   name: Tutorial_point_service
spec:
   ports:
   - port: 8080
     targetPort: 31999
```

上面的配置将创建一个名为 `Tutorial_point_service` 的服务。

## 带有选择器的服务配置文件

```yaml
apiVersion: v1
kind: Service
metadata:
   name: Tutorial_point_service
spec:
   selector:
      application: "My Application" -------------------> (Selector)
   ports:
   - port: 8080
     targetPort: 31999
```

在这个例子中，我们有一个选择器；所以为了传输流量，我们需要手动创建一个端点。

```yaml
apiVersion: v1
kind: Endpoints
metadata:
   name: Tutorial_point_service
subnets:
   address:
      "ip": "192.168.168.40" -------------------> (Selector)
   ports:
      - port: 8080
```

在上面的代码中，我们创建了一个端点，它将流量路由到定义为 `192.168.168.40:8080` 的端点。

## 多端口服务创建

```yaml
apiVersion: v1
kind: Service
metadata:
   name: Tutorial_point_service
spec:
   selector:
      application: “My Application” -------------------> (Selector)
   ClusterIP: 10.3.0.12
   ports:
      - name: http
        protocol: TCP
        port: 80
        targetPort: 31999
      - name: https
        protocol: TCP
        port: 443
        targetPort: 31998
```

## 服务类型

`ClusterIP` - 这有助于限制集群内的服务。它公开定义的 Kubernetes 集群中的服务。

```yaml
spec:
   type: NodePort
   ports:
   - port: 8080
     nodePort: 31999
     name: NodeportService
```

`NodePort` - 它将在已部署节点上的静态端口上公开服务。`NodePort` 服务将路由到的 `ClusterIP` 服务会自动创建。可以使用 `NodeIP:nodePort` 从集群外部访问该服务。

```yaml
spec:
   ports:
   - port: 8080
     nodePort: 31999
     name: NodeportService
     clusterIP: 10.20.30.40
```

`负载均衡器` - 它使用云提供商的负载均衡器。`NodePort` 和 `ClusterIP` 服务是自动创建的，外部负载均衡器将路由到这些服务。

服务类型为节点端口的完整服务 `yaml` 文件。尝试自己创建一个。

```yaml
apiVersion: v1
kind: Service
metadata:
   name: appname
   labels:
      k8s-app: appname
spec:
   type: NodePort
   ports:
   - port: 8080
     nodePort: 31999
     name: omninginx
   selector:
      k8s-app: appname
      component: nginx
      env: env_name
```