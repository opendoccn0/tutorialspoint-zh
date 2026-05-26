# Pygame - 错误和异常

顶级 pygame 模块将 `pygame.error` 定义为标准 Pygame 异常。每当 pygame 或 SDL 操作失败时，就会引发此异常。您可以发现任何预期的问题并处理错误。异常总是通过有关问题的描述性消息引发。

```python
>>> import pygame
pygame 1.9.6
Hello from the pygame community. https://www.pygame.org/contribute.html
>>> screen = pygame.display.set_mode((640, -1))
Traceback (most recent call last):
   File "<pyshell#1>", line 1, in <module>
      screen = pygame.display.set_mode((640, -1))
pygame.error: Cannot set negative sized display mode
```

派生自 `RuntimeError` 异常，也可用于捕获这些引发的错误。

```python
>>> try:
   screen = pygame.display.set_mode((640, -1))
except pygame.error as e:
   print ("unable to set display: ", e)

unable to set display Cannot set: negative sized display mode
```

该模块中还有两个函数用于设置和检索错误消息。

## 设置错误（错误消息）

SDL 维护内部错误消息。当引发 `pygame.error()` 标准 pygame 异常时，该字符串将用作错误消息。

它获取当前的错误消息。

## 获取错误（）

它返回字符串作为 `pygame.error()` 消息的错误消息。