# Docker - 使用容器

在本章中，我们将详细探讨我们可以使用容器做什么。

## docker top

使用此命令，您可以查看容器内的顶级进程。

### 句法

```
docker top ContainerID
```

### 选项

*   `ContainerID` - 这是您想要查看顶级进程的容器 ID。

### 返回值

输出将显示容器内的顶级进程。

### 例子

```
sudo docker top 9f215ed0b0d3
```

上面的命令将显示容器内的顶级进程。

### 输出

当我们运行上面的命令时，它将产生以下结果 -

![docker top](img/f98d70397f792dfee1d6e62377142e8b.png)

## docker stop

该命令用于停止正在运行的容器。

### 句法

```
docker stop ContainerID
```

### 选项

*   `ContainerID` - 这是需要停止的容器 ID。

### 返回值

输出将给出已停止容器的 ID。

### 例子

```
sudo docker stop 9f215ed0b0d3
```

上述命令将停止 Docker 容器`9f215ed0b0d3`。

### 输出

当我们运行上面的命令时，它将产生以下结果 -

![docker stop](img/c1311f6e5c2631783af387a0d9e0c1d1.png)

## docker rm

该命令用于删除容器。

### 句法

```
docker rm ContainerID
```

### 选项

*   `ContainerID` - 这是需要删除的容器 ID。

### 返回值

输出将给出已删除容器的 ID。

### 例子

```
sudo docker rm 9f215ed0b0d3
```

上面的命令将删除 Docker 容器`9f215ed0b0d3`。

### 输出

当我们运行上面的命令时，它将产生以下结果 -

![docker rm](img/785a24399ed5be230c12cf330059de3e.png)

## docker stats

该命令用于提供正在运行的容器的统计信息。

### 句法

```
docker stats ContainerID
```

### 选项

*   `ContainerID` - 这是需要提供统计信息的容器 ID。

### 返回值

输出将显示容器的 CPU 和内存利用率。

### 例子

```
sudo docker stats 9f215ed0b0d3
```

上述命令将提供容器`9f215ed0b0d3`的 CPU 和内存利用率。

### 输出

当我们运行上面的命令时，它将产生以下结果 -

![docker stats](img/7914d35b1e8561ec5f7a17a7c38a398b.png)

## docker attach

此命令用于附加到正在运行的容器。

### 句法

```
docker attach ContainerID
```

### 选项

*   `ContainerID` - 这是您需要附加的容器 ID。

### 返回值

没有任何

### 例子

```
sudo docker attach 07b0b6f434fe
```

上面的命令将附加到 Docker 容器`07b0b6f434fe`。

### 输出

当我们运行上面的命令时，它将产生以下结果 -

![docker attach](img/55e426ff248cfc89c746f7ae350e624a.png)

连接到 Docker 容器后，您可以运行上述命令来查看该 Docker 容器中的进程利用率。

![docker attach container](img/699d941aece8d2c99ebfb06321f18adb.png)

## docker pause

该命令用于暂停正在运行的容器中的进程。

### 句法

```
docker pause ContainerID
```

### 选项

*   `ContainerID` - 这是您需要暂停容器中进程的容器 ID。

### 返回值

暂停容器的`ContainerID`。

### 例子

```
sudo docker pause 07b0b6f434fe
```

上述命令将暂停正在运行的容器`07b0b6f434fe`中的进程。

### 输出

当我们运行上面的命令时，它将产生以下结果 -

![docker pause](img/bdc7b906c61763c52d808c822342c948.png)

## docker unpause

此命令用于取消暂停正在运行的容器中的进程。

### 句法

```
docker unpause ContainerID
```

### 选项

*   `ContainerID` - 这是您需要取消暂停容器中进程的容器 ID。

### 返回值

正在运行的容器的`ContainerID`。

### 例子

```
sudo docker unpause 07b0b6f434fe
```

上述命令将取消暂停正在运行的容器中的进程：`07b0b6f434fe`。

### 输出

当我们运行上面的命令时，它将产生以下结果 -

![docker unpause](img/c098198ef4df80cf0849dd05ebefa078.png)

## docker kill

该命令用于终止正在运行的容器中的进程。

### 句法

```
docker kill ContainerID
```

### 选项

*   `ContainerID` - 这是您需要终止容器中进程的容器 ID。

### 返回值

正在运行的容器的`ContainerID`。

### 例子

```
sudo docker kill 07b0b6f434fe
```

上面的命令将杀死正在运行的容器`07b0b6f434fe`中的进程。

### 输出

当我们运行上面的命令时，它将产生以下结果 -

![docker kill](img/25b9a119cce6b9c39c6b530a68e13b71.png)

## Docker——容器生命周期

下图解释了 Docker 容器的整个生命周期。

![容器生命周期](img/15997637e77d217434c90a19f8fd98f6.png)

*   最初，Docker 容器将处于已`创建`状态。
*   然后当使用 Docker `run`命令时，Docker 容器就进入运行状态。
*   Docker `kill`命令用于终止现有的 Docker 容器。
*   Docker `pause`命令用于暂停现有的 Docker 容器。
*   Docker `stop`命令用于暂停现有的 Docker 容器。
*   Docker `run`命令用于将容器从`停止`状态恢复到`运行`状态。