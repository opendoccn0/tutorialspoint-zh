# 厨师 - 图书馆

* * *

Chef 中的库提供了一个封装编译逻辑的地方，以便食谱保持整洁和干净。

## 创建库

### `步骤 1` - 在食谱库中创建一个辅助方法。

```
vipin@laptop:~/chef-repo $ subl cookbooks/my_cookbook/libraries/ipaddress.rb 
class Chef::Recipe 
def netmask(ipaddress) 
IPAddress(ipaddress).netmask 
end 
end
```

### `步骤 2` - 使用辅助方法。

```
vipin@laptop:~/chef-repo $ subl cookbooks/my_cookbook/recipes/default.rb 
ip = '10.10.0.0/24' 
mask = netmask(ip) # here we use the library method 
Chef::Log.info("Netmask of #{ip}: #{mask}") 
```

### `步骤 3` - 将修改后的食谱上传到 Chef 服务器。

```
vipin@laptop:~/chef-repo $ knife cookbook upload my_cookbook 
Uploading my_cookbook [0.1.0] 
```

## 测试库

```
user@server $ sudo chef-client 
...TRUNCATED OUTPUT... 
[2013-01-18T14:38:26+00:00] INFO: Netmask of 10.10.0.0/24: 
255.255.255.0 
...TRUNCATED OUTPUT... 
```

## 工作方式

Chef 库代码可以打开 `Chef::Recipe` 类并添加新方法，如 `步骤 1` 中所做的那样。这一步不是最简洁的方法，但却是最简单的方法。

```
class Chef::Recipe 
def netmask(ipaddress) 
... 
end 
end
```

## 最佳实践

一旦我们打开 `Chef::recipe` 类，就会发生一些变化，导致它被污染。作为最佳实践，在库中引入新的子类并将方法定义为类方法始终是更好的方法。这避免了拉取 `Chef::recipe` 命名空间。

```
vipin@laptop:~/chef-repo $ subl cookbooks/my_cookbook/libraries/ipaddress.rb 
class Chef::Recipe::IPAddress 
def self.netmask(ipaddress) 
IPAddress(ipaddress).netmask 
end 
end 
```

我们可以使用菜谱中的方法，例如

```
IPAddress.netmask(ip) 
```