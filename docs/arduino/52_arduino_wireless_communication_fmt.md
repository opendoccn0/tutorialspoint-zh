# Arduino - 无线通信

无线发射器和接收器模块工作频率为 315 Mhz。它们可以轻松安装到面包板中，并与微控制器很好地配合，以创建非常简单的无线数据链路。对于一对发射器和接收器，模块只能单向通信数据，但是，您需要两对（不同频率）才能充当发射器/接收器对。

**注** - 这些模块是不加区别的，并且会收到相当多的噪音。发射器和接收器都工作在公共频率上并且没有ID。

![无线通信](img/2622f7cda020eaf3ce747d5c69e14009.png)

## 接收模块规格

*   产品型号 – `MX-05V`
*   工作电压 – `DC5V`
*   静态电流 - `4mA`
*   接收频率 – `315Mhz`
*   接收灵敏度 – `-105DB`
*   尺寸 - `30 * 14 * 7mm`

## 发射模块规格

*   产品型号 – `MX-FS-03V`
*   发射距离 – `20-200`米（不同电压，不同结果）
*   工作电压 – `3.5-12V`
*   尺寸 - `19 * 19mm`
*   工作模式 - `AM`
*   传输速率 – `4KB/秒`
*   发射功率 – `10mW`
*   发射频率 – `315Mhz`
*   外接天线 - `25cm`普通多芯或单芯线
*   引脚排列从左 → 右 – (`DATA`; `VCC`; `GND`)

## 所需组件

您将需要以下组件 -

*   `2` × `Arduino UNO` 板
*   `1` × 射频链路发射器
*   `1` × 射频链路接收器

## 程序

按照电路图进行连接，如下图所示。

![无线通讯连接](img/bb71d12ca8ba72a3649dee79f6219313.png)

## 草图

在计算机上打开 `Arduino IDE` 软件。使用 `Arduino` 语言进行编码将控制您的电路。单击“新建”打开一个新的草图文件。

![草图](img/120fca9ed5afad0e7f779417f4f01fb5.png)

**注意** - 您必须在 `Arduino` 库文件中包含键盘库。将 `VirtualWire.lib` 文件复制并粘贴到库文件夹中，如下面的屏幕截图中突出显示的那样。

![Arduino库文件](img/d496d0b98588bc84ee3c21d94c934f27.png)

## 发射器的 Arduino 代码

```cpp
//simple Tx on pin D12
#include <VirtualWire.h>
char *controller;

void setup() {
   pinMode(13,OUTPUT);
   vw_set_ptt_inverted(true);
   vw_set_tx_pin(12);
   vw_setup(4000);// speed of data transfer Kbps
}

void loop() {
   controller="1" ;
   vw_send((uint8_t *)controller, strlen(controller));
   vw_wait_tx(); // Wait until the whole message is gone
   digitalWrite(13,1);
   delay(2000);
   controller="0" ;
   vw_send((uint8_t *)controller, strlen(controller));
   vw_wait_tx(); // Wait until the whole message is gone
   digitalWrite(13,0);
   delay(2000);
}
```

## 注意事项代码

这是一个简单的代码。首先，它将发送字符“1”，两秒后它将发送字符“0”，依此类推。

## 接收器的 Arduino 代码

```cpp
//simple Rx on pin D12
#include <VirtualWire.h>

void setup() {
   vw_set_ptt_inverted(true); // Required for DR3100
   vw_set_rx_pin(12);
   vw_setup(4000); // Bits per sec
   pinMode(5, OUTPUT);
   vw_rx_start(); // Start the receiver PLL running
}

void loop() {
   uint8_t buf[VW_MAX_MESSAGE_LEN];
   uint8_t buflen = VW_MAX_MESSAGE_LEN;
   if (vw_get_message(buf, &buflen)) // Non-blocking {
      if(buf[0]=='1') {
         digitalWrite(5,1);
      }
      if(buf[0]=='0') {
         digitalWrite(5,0);
      }
   }
}
```

## 注意事项代码

连接到 `Arduino` 板上引脚 `5` 的 `LED` 在接收到字符“1”时打开，在接收到字符“0”时关闭。