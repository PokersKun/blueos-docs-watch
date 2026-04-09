# sim 卡管理

更新时间：2024/10/11 11:55:18


## 接口声明


```
{ "name": "blueos.telephony.simManager" }
```

复制代码
## 导入模块


```
import simManager from '@blueos.telephony.simManager' 或 const simManager = require('@blueos.telephony.simManager')
```

复制代码
## 接口定义


### simManager.getSimOperators(OBJECT)

 获取 Sim 卡的运营商信息


#### 权限要求

 电话权限


#### 参数：


| 参数名 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| success | Function | 否 | 成功回调 |
| fail | Function | 否 | 失败回调 |
| complete | Function | 否 | 执行结束后的回调 |


##### success 返回值：


| 参数名 | 类型 | 说明 |
| --- | --- | --- |
| operators | Array | SIM 卡列表信息 |
| size | Number | Sim 卡数量 |


##### fail 返回错误代码：


| 错误码 | 说明 |
| --- | --- |
| 201 | 用户拒绝，获取电话权限失败 |
| 207 | 用户拒绝并勾选不再询问复选框 |
| 1001 | 未插入 sim 卡 |
| 1002 | 获取运营商信息失败 |


##### SIM 卡列表项参数：


| 参数名 | 类型 | 说明 |
| --- | --- | --- |
| operator | String | 返回 Sim 卡的运营商信息<br>运营商信息说明：此处统一返回 MCC+MNC，即移动国家代码 + 移动网络代码；<br>中国移动：46000，46002，46004，46007；<br>中国联通：46001，46006，46009；<br>中国电信：46003，46005，46011；<br> [其余 MCC+MNC](https://www.mcc-mnc.com/ ) |
| slotIndex | Number | 卡槽序号 |


#### 示例：


```
simManager.getSimOperators({
  success(data) {
    console.log(`size: ${data.size}`)
    for (const i in data.operators) {
      console.log(`operator: ${data.operators[i].operator},
        slotIndex:${data.operators[i].slotIndex},
        isDefaultDataOperator:${data.operators[i].isDefaultDataOperator},`)
    }
  },
  fail(data, code) {
    console.log(`handling fail, code = ${code}, errorMsg=${data}`)
  },
})
```

复制代码上一篇[电话](/api/system/telephony-service/)下一篇[基础硬件能力](/api/system/hardware/)[接口声明](/api/system/simManager/#接口声明)[导入模块](/api/system/simManager/#导入模块)[接口定义](/api/system/simManager/#接口定义)[simManager.getSimOperators(OBJECT)](/api/system/simManager/#simmanagergetsimoperatorsobject)![vivo官方邮箱](https://zhanstatic.vivo.com.cn/wukong/img/f8d9770e-80da-43bc-9a6b-a47ac2d1f321.png) 官方邮箱发送邮箱![vivo微信公众号](https://zhanstatic.vivo.com.cn/wukong/img/f3d7a31c-8880-4918-9e80-0bbb6e571081.png)微信公众号扫一扫
