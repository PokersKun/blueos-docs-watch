# websocket

更新时间：2023/12/25 11:01:05


## 接口声明


```
{ "name": "blueos.network.webSocket" }
```

复制代码
## 导入模块


```
import websocketfactory from '@blueos.network.webSocket' 或 const websocketfactory = require('@blueos.network.webSocket')
```

复制代码
## 接口定义


### 方法


### websocketfactory.create(OBJECT)

 创建 websocket 实例


#### 参数：


| 参数名 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| url | String | 是 | 请求 url， 必须是 wss 或 ws 协议 |
| header | Object | 否 | 请求头，header 中不能设置 Referer |
| protocols | StringArray | 否 | 子协议组 |


#### 返回值：


| 类型 | 描述 |
| --- | --- |
| `WebSocket` | 返回一个 WebSocket 对象，请参考 WebSocket 对象 |


#### 示例：


```
ws = websocketfactory.create({
  url: 'ws://test:8088',
  header: {
    'content-type': 'application/json',
  },
  protocols: ['protocol'],
})
```

复制代码
---


## WebSocket

 WebSocket 对象提供了用于创建和管理 WebSocket 连接，以及可以通过该连接发送和接收数据的 API。


## 方法


### WebSocket.send(OBJECT)

 向服务器发送数据


#### 参数：


| 参数名 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| data | String | ArrayBuffer | 是 | 发送的消息 |
| success | Function | 否 | 成功回调 |
| fail | Function | 否 | 失败回调 |


#### 示例：


```
ws.send({
  data: 'send message',
  success: function () {
    console.log(`send success`)
  },
  fail: function (data, code) {
    console.log(`handling fail, code = ${code}`)
  },
})
```

复制代码
### WebSocket.close(OBJECT)

 关闭当前连接


#### 参数：


| 参数名 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| code | Number | 否 | 关闭链接的状态号 ，默认 1000 |
| reason | String | 否 | 关闭的原因 |
| success | Function | 否 | 接口调用成功的回调函数 |
| fail | Function | 否 | 接口调用失败的回调函数 |


#### 示例：


```
ws.close({
  code: 1000,
  reason: 'close as normal',
  success: function () {
    console.log(`close success`)
  },
  fail: function (data, code) {
    console.log(`handling fail, code = ${code}`)
  },
})
```

复制代码
## 属性


### WebSocket.onOpen

 用于指定连接成功后的回调函数


#### 参数：


| 参数名 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| callback | Function | 否 | 打开连接回调 |


#### 示例：


```
ws.onOpen = function () {
  console.log(`connect open`)
}
```

复制代码
### WebSocket.onMessage

 用于指定当从服务器接受到信息时的回调函数


#### 参数：


| 参数名 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| callback | Function | 否 | 服务器返回消息事件回调 |


#### callback 参数：


| 参数名 | 类型 | 说明 |
| --- | --- | --- |
| data | String | ArrayBuffer | 监听器接收到的消息，消息类型与发送类型一致 |


#### 示例：


```
ws.onMessage = function (data) {
  console.log(`message is ${data.data}`)
}
```

复制代码
### WebSocket.onClose

 用于指定连接关闭后的回调函数


#### 参数：


| 参数名 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| callback | Function | 否 | 关闭连接事件回调。 |


#### callback 参数：


| 参数名 | 类型 | 说明 |
| --- | --- | --- |
| code | Number | 服务器返回关闭的状态码。 |
| reason | String | 服务器返回的关闭原因。 |
| wasClean | Boolean | 是否正常关闭。 |


#### 示例：


```
ws.onClose = function (data) {
  console.log(
    `onclose:data.code = ${data.code}, data.reason = ${data.reason}, data.wasClean = ${data.wasClean}`
  )
}
```

复制代码
### WebSocket.onError

 用于指定连接失败后的回调函数


#### 参数：


| 参数名 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| callback | Function | 否 | 连接错误回调 |


#### callback 参数：


| 参数名 | 类型 | 说明 |
| --- | --- | --- |
| data | String | 监听器接收到的消息。 |


#### 示例：


```
ws.onError = function (data) {
  console.log(`onerror data.data = ${data.data}`)
}
```

复制代码上一篇[数据请求](/api/system/fetch/)下一篇[网络状态](/api/system/network/)[接口声明](/api/system/websocket/#接口声明)[导入模块](/api/system/websocket/#导入模块)[接口定义](/api/system/websocket/#接口定义)[方法](/api/system/websocket/#方法)[websocketfactory.create(OBJECT)](/api/system/websocket/#websocketfactorycreateobject)[WebSocket](/api/system/websocket/#span-idwebsocket-websocket-span)[方法](/api/system/websocket/#方法-1)[WebSocket.send(OBJECT)](/api/system/websocket/#websocketsendobject)[WebSocket.close(OBJECT)](/api/system/websocket/#websocketcloseobject)[属性](/api/system/websocket/#属性)[WebSocket.onOpen](/api/system/websocket/#websocketonopen)[WebSocket.onMessage](/api/system/websocket/#websocketonmessage)[WebSocket.onClose](/api/system/websocket/#websocketonclose)[WebSocket.onError](/api/system/websocket/#websocketonerror)![vivo官方邮箱](https://zhanstatic.vivo.com.cn/wukong/img/f8d9770e-80da-43bc-9a6b-a47ac2d1f321.png) 官方邮箱发送邮箱![vivo微信公众号](https://zhanstatic.vivo.com.cn/wukong/img/f3d7a31c-8880-4918-9e80-0bbb6e571081.png)微信公众号扫一扫
