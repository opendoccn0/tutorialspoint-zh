# 厨师 - Ruby宝石与食谱

食谱是食谱的关键构建块，基本上是 Ruby 代码。可以在 Chef 配方中使用所有 Ruby 语言功能。大多数时候，Ruby 内置功能就足够了，但有时可能需要使用额外的 Ruby gem。例如，如果需要从菜谱本身访问 MySQL 数据库。

厨师食谱有能力获得所需的Ruby宝石，以便在同一食谱中使用它们。

## 在给定的配方中使用 iptable Gem

**步骤 1** - 编辑食谱的默认配方并安装要在配方中使用的 gem。

```ruby
vipin@laptop:~/chef-repo $ subl 
cookbooks/my_cookbook/recipes/default.rb 
chef_gem 'ipaddress' 
require 'ipaddress' 
ip = IPAddress("192.168.0.1/24") 
Chef::Log.info("Netmask of #{ip}: #{ip.netmask}")
```

**步骤 2** - 将修改后的食谱上传到 Chef 服务器。

```ruby
vipin@laptop:~/chef-repo $ knife cookbook upload my_cookbook 
Uploading my_cookbook [0.1.0]
```

**步骤 3** - 运行 Chef 客户端以查看输出。

```ruby
user@server $ sudo chef-client 
...TRUNCATED OUTPUT... 
[2013-01-18T14:02:02+00:00] INFO: Netmask of 192.168.0.1: 
255.255.255.0 
...TRUNCATED OUTPUT...
```

## 工作方式

Chef 运行步骤由编译阶段和执行阶段组成，其中编译阶段编译所有资源，执行阶段Chef 运行资源提供程序以将节点收敛到所需状态。如果需要食谱中的任何特定 Ruby gem，则需要在复杂化阶段安装该 gem。

`Chef_gem` 资源将执行完全相同的操作，并且在 Chef 中，Omnibus 是唯一的工作方式。它的主要功能是让Chef自己可以使用宝石。