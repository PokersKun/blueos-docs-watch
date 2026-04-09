# image-animator

更新时间：2023/12/21 13:49:50

 图片帧动画播放器。


### 属性

 支持[通用属性](/component/common/common-attributes/)还支持如下属性：


| 名称 | 类型 | 默认值 | 必填 | 描述 |
| --- | --- | --- | --- | --- |
| images | `Array<ImageFrame>` | - | 是 | 设置图片帧信息集合。每一帧的帧信息包含图片路径、图片大小和图片位置信息。目前支持的图片格式为 png。 |
| predecode | `Number` | 0 | 否 | 是否启用预解码，默认值为 0，即不启用预解码，如该值设为 2，则播放当前页时会提前加载后面两张图片至缓存以提升性能 |
| iteration | number | string | infinite | 否 | 设置帧动画播放次数。number 表示固定次数，infinite 枚举表示无限次数播放。 |
| reverse | `boolean` | false | 否 | 设置播放顺序。false 表示从第 1 张图片播放到最后 1 张图片； true 表示从最后 1 张图片播放到第 1 张图片。 |
| fixedsize | `boolean` | true | 否 | 设置图片大小是否固定为组件大小。true 表示图片大小与组件大小一致，此时设置图片的 width 、height 、top 和 left 属性是无效的。false 表示每一张图片的独设置。 |
| duration | `String` | - | 是 | 每一帧图片的播放时长，单位支持[s(秒)或者 ms(毫秒)]，默认单位为 ms。示例:'1000ms' |
| fillmode | `String` | forwards | 否 | 指定帧动画执行结束后的状态。可选项有：none：恢复初始状态。forwards：保持帧动画结束时的状态 |
| transition-timing-function | `String` | linear | 否 | 运动曲线的属性值。 |
| poster | `String` | first | 否 | 设置帧动画不执行时的展示。可选项有：first：展示第一帧图片；last：展示最后一帧图片 |

 ImageFrame 说明


| 名称 | 类型 | 默认值 | 必填 | 描述 |
| --- | --- | --- | --- | --- |
| src | `<uri>` | - | 是 | 图片路径，图片格式为 png。 |
| width | `<length>` | 0 | 否 | 图片宽度。示例:'100px' |
| height | `<length>` | 0 | 否 | 图片高度。 示例:'100px' |
| top | `<length>` | 0 | 否 | 图片相对于组件左上角的纵向坐标。示例:'100px' |
| left | `<length>` | 0 | 否 | 图片相对于组件左上角的横向坐标。 示例:'100px' |
| duration | `Number` | - | 否 | 每一帧图片的播放时长，单位毫秒。示例:100 |


#### transition-timing-function 属性值:


| 值 | 描述 |
| --- | --- |
| linear | 规定以相同速度开始至结束的过渡效果（等于 cubic-bezier(0,0,1,1)）。 |
| ease | 规定慢速开始，然后变快，然后慢速结束的过渡效果（cubic-bezier(0.25,0.1,0.25,1)）。 |
| ease-in | 规定以慢速开始的过渡效果（等于 cubic-bezier(0.42,0,1,1)）。 |
| ease-out | 规定以慢速结束的过渡效果（等于 cubic-bezier(0,0,0.58,1)）。 |
| ease-in-out | 规定以慢速开始和结束的过渡效果（等于 cubic-bezier(0.42,0,0.58,1)）。 |
| cubic-bezier(n,n,n,n) | 在 cubic-bezier 函数中定义自己的值。可能的值是 0 至 1 之间的数值。 |


### 样式

 支持[通用样式](/component/common/common-styles/)


### 事件

 支持[通用事件](/component/common/common-events/)外，还支持如下事件：


| 名称 | 参数 | 描述 |
| --- | --- | --- |
| start | - | 帧动画启动时触发。 |
| pause | - | 帧动画暂停时触发。 |
| stop | - | 帧动画结束时触发。 |
| resume | - | 帧动画恢复时触发。 |
| updatetime | {currentTime} | 帧动画播放过程中触发。 |


### 支持如下方法


| 名称 | 参数 | 描述 |
| --- | --- | --- |
| start | - | 开始播放图片帧动画。再次调用，重新从第 1 帧开始播放。 |
| pause | - | 暂停播放图片帧动画。 |
| stop | - | 停止播放图片帧动画。 |
| resume | - | 继续播放图片帧。 |
| getState | - | 获取播放状态。playing：播放中。paused：已暂停 stopped：已停止。 |


### 示例


```javascript
<template>
  <div class="container">
    <image-animator class="animator" id="animator" images="{{frames}}" />
    <div class="btn-box">
      <input class="btn" type="button" value="start" onclick="handleStart" />
      <input class="btn" type="button" value="stop" onclick="handleStop" />
      <input class="btn" type="button" value="pause" onclick="handlePause" />
      <input class="btn" type="button" value="resume" onclick="handleResume" />
    </div>
  </div>
</template>

<script>
  export default {
    data: {
      frames: [
        {
          src: '/common/asserts/heart78.png',
        },
        {
          src: '/common/asserts/heart79.png',
        },
      ],
    },
    onReady() {
      let state = this.$element('animator').getState()

      switch (state) {
        case 'playing':
          //实现具体的业务逻辑
          break
        case 'paused':
          //实现具体的业务逻辑
          break
        case 'stopped':
          //实现具体的业务逻辑
          break
      }
    },
    handleStart() {
      this.$element('animator').start()
    },
    handlePause() {
      this.$element('animator').pause()
    },
    handleResume() {
      this.$element('animator').resume()
    },
    handleStop() {
      this.$element('animator').stop()
    },
  }
</script>
```

复制代码
# image-animator组件

图片帧动画播放器。基础用法
```css
<script>
export default {
  data() {
    return {
      frames: Array.from(
        { length: 10 },
        (v, k) => (v = { src: `/assets/images/animate/pic${k}.png` })
      ),
      duration: '330ms'
    }
  },
  onShow() {
    this.$element('animator').start()
  }
}
</script>

<template>
  <div class="justify-center items-center bg-white">
    <image-animator
      class="w-[500px] h-[400px]"
      id="animator"
      duration="{{ duration }}"
      images="{{ frames }}"
    />
  </div>
</template>

<style>
@tailwind utilities;
</style>
```

 复制代码![图标](data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAALAAAACwCAYAAACvt+ReAAAACXBIWXMAACxLAAAsSwGlPZapAAAAAXNSR0IArs4c6QAAAARnQU1BAACxjwv8YQUAAAdPSURBVHgB7d3tcRRHEMbxB5e/AxkMEUAGjCMwGUgZmAykDIwjkIgAE8EdEQAR3DkCRATydd0tCL3MzOretqf/v6op2zUF1u32tXp6d2clAAAAAAAAAAAAAAAAAAAAAAAAAIE8EUpebcbT1Xiuw/q2Gt9XY7kacwGNnq3GmdYBdD2RsViNi9VIAgpONK3AvS+Q3wi4x5mmG7i3x1sBN1hW8xK8w8gCNhbyFbzXm5/5mRDeqXwF7s1BKQF9lq+gvTlmCi56H9h+BX+Tb9afvlJQvym2LP9eKbDoAfyn/AvdF44ewD1kr9dCSEm+FmylEbadFjkD91Q7ZgUVOYB7qH8HWQhnIV9lQmksFFTUPnBSfyc9ZD84agmR1Z+Q7bSoAdxT/Tt4rYCiBnCPV6+yEIIF79QXZY8dScFEzMA93zuQFUzEAO6x/h28VjAR22h2+2Svl16tjXbox/+PKloGtvKh5/sG7LMlBRItgLP6F6ofHC2Ae65/B1mBRKuBe65/B6Hq4EgZOCvGfbP2GcM8ZvS74jjkSb3S3Rtrkg4nr8YXBRCphJhp9/WhBcknre9s+2/z38vKnxk6IS9X44XWvdtdf7nmq/GH0JVdXKq1Gvqddl+O2N9l3YNL7eY+Ze9bBeCWrO2C4YMOu7rPWgfzNkGchW6c63GBa3/umAu/pMdnZbad6oTVl2MCYAqBe1vS+C/hQmyI7Z4F75gNq61USJqupHGlhX320Dv3eDYmeC1bZflxqvbfKgSxQ2OC17KuxwscSevWYGsQJ8GFpPbsdC7/zkVN3I2ktuC1jHSqfljHoSWIbS/ksNtQeWDlQNSaMKutbLoQJulMcYN30Fr70yOemCSCd5DFos6dheon7VRxtNTEM2ESzhSj2zCW3XREKTFxSSxaSizL1koJuhJHZMFZOkELxa71kuqLushf8KNKqmffE6HlNbpJOLjar0cyy0+1Y8WC7sCSaBONkUQWnhTLrnQdxjlX+Zi9Ew4iiYXbYwyv1e2qI+FxX4hcmX+v+pPBEdlj/v8U5i14T4W9q71dPgkPsSBlMXdEtd3VL4QaC9LSMeTCxh7VrvFnoSarfAy5vLxHpeyxEFrUFnOUEXtSq98uhFaXKncj3PDUhajdy/teaDUvzFmiyHLCUwDnyvwXodW/lXk3N/57CuCXhbm5Ar4neAt2rJaF+dKxnhRPAZwKc1+FsT4V5sjAe1A6qEthrFLJleSElwCuZQTq3/GWhTk3r+vyEsC1q0NLYaxlZd7FFTkCOK7aopcA3iGuz+/esjKf5ICXAE6FuaUQVsS31aMjBDBc8xLAXGXDvXoIYBZ4gfVQQhDAj5Mq80s54CWAl5X5JIyVKvMuyrZeAjjCvr+71sXFITJwXKUv/ZXIwDu3LMy5uX91QkrHzM3NUZ4CuHRQKSHGKx2z73LCUwDXbsCmG9EuqVx2zeVELxnYZKFVrsxzf/Ue1B6rfye0Kr1Pz9Vj9d6UNjbhwLcrbWxSe2J5UrxdiftYmHO1n8ERnaq8Xvgg7E0Suytuq7a5XxL2it0VHy+pswTg8Waej5X5t8JDzirzl8LedblV/gEklbPvQg55zMB2jb60kZ8FL1n4rlr2nQsHk1XOJrxm61dJ5ePF4u0IbMFBR6JN7b0iF8LBZdWzyhvhL5F9J+tSlBIlSbzse9KS6idoprgWqnceknBUtTcX2ThTPH+rflxOhEmoLVKinSz7wtaOx0yYjKR6KWEjq3/2Ra0dB9qME9RSStiJ6/nxo5bgtcGFnom6VFsQ99heaw1ebvyfMLuM3FIP95aFWnq9Nj4Lk5dUbx/11J1o6TbYsGOSBBeS2hZ1w2o8yZ+k9t82BK9DtlhrDWI7wSfyw0qGMZ8tCS5ZENsJvG4cF5r2ybbPM1P75yF4O5DUfsKnGsi2OG2tdW+OJHShtVacWiBbxrXAbS0Xbtf26IT1Pq+3GPao+aF6x882/6+ZtvuZ6fd2JGu7YBiGZcILrRd8SbtjQXu6+bsfk23vG1kBPFEMw4Ogu2Z7iC1X4+uNf7/Sw1vBps3PYqXB080/s/ZTpkQ5t2HMtJvM5mHMFESk98R9VRyfFESkAHa1ad2W5goiUp1ktedC/W96YjX4cwURKQPbiY2wcXOozamjvSs5Qm1Y2zuuK9ECeK7+zRVIxF5hz5v/hap/TbQMbHquEcO0zwYRA7jnGnGuYMjAfZkrmKjXy3usg5er8ULBRMzAZq7+RLpU/kPUAO5xscPrsQJJ8nV3WctICijyPaM91cFLBax/TdQSwvTUTpsrqMgB3FM7bS6Ek+SrxqX+xR0L+QrU+0boDfsilxCmh3ZaqPt/b4sewHP5F+r+X/zK2mieygXqX9yxkK+Apf69IXoJYd7LL7aPwo9dezxlXhsLUT5go+UNR1MbJwJuOJef4D0XcI9zTT94eccbipKmuRGg/UxZ+AVbcD4saR0ww1aox/Bd6ytttq/blQAAAAAAAAAAAAAAAAAAAAAAAICt/Q82HEHliDVxuwAAAABJRU5ErkJggg==)![图标](data:image/png;base64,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)![图标](data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAALAAAACwCAYAAACvt+ReAAAACXBIWXMAACxLAAAsSwGlPZapAAAAAXNSR0IArs4c6QAAAARnQU1BAACxjwv8YQUAABJLSURBVHgB7Z0/tNzEFcbv8zPGBhwDOaGKXZkKpwmpIA1OhStTBRpIE0IDXdJAqlBBKkgBpCKV05EmpIIm0EEDVKHCqeAEYgw2trHN/t5qnvfpjWZGWkk730i/c+Rd75+3u9Knq2/uzNzZspk2HFhs29V2YGXbqh6z6v5Ww/tvVtuN2n23Xa+2GzaTxJbN+FgV6sFq4/6Y++t7Wwr5qs3CbmQW8BIEe8iWIr29+n+OIGqEfHXl/qSZsoBvs6VouT1omiDia7YU9DWbIFMTsBPtYSvvtxONEfR3NiExT0HAJYu2CSfmy9VtsZR6QJ2nxc/eZtPGCfmKFUhpAka4RNojNjdQ67iofMkKavyVcpDJHtxhy4g7E4doXISQ1QU8C3c95IWsKmCswp02C7cvZIWsJuDZ4w4LIiYNJ9PjpyQCsgpE3W2bGRKiMEKWyFooCBjB3mVzOmxsJGxF7gLGLhB1Z7uwGRgth4gvW6bkKow56uYFXdPfWIbROEcBz1E3T4jGiDgrb5xTg4gMAzndWbx5wjFxQ03p0btpGZCLUDiRfmRzhkEFrMTXloGlyEHApMeOWp5R91S1HbPlCTYmCOTCYju/2N6z/MjCUmxaNHdUW04g1qcX2zM2vmibcCJ+ebF9Znlxqdo2wiYv2Xjd3MT76GL7x2I7bXl1U3NScSU4Y8uo/LHlA5kifPFV2wCbEDA/lsiW2ziGPyy2P1ve4ysQ8pnq/vuWD27iK+m2URt3Y1sIJ97c5qARef9mWpy1/Lwx2YmLNmLjbkwB55xp+HCxHTct8MWP2NJS5MSoGYqxpo/nLN7HTU+8wHd+2vJj1GM9hoBzz/H+znR52PJktGM+tIXIXbw0ij41bU5afjbCgY3guw02vnjICMzfpoMi5961XCNYG3L+DS6ADaazIQXMaLLcK948avo8ZHmDBo7aQAwlYDopDln+nDJ9zlj+0Nlxlw3AEAKmd+2I5c8JK0PAZCOOWf4wTLb3nte+BUzUza17uIkSxOtQsUK9l0DoU8AY9sG8zgCU4H8dufvgVbASvTXs+xKw6yJWGoheQgbC8UvTAY30lpnoS8B4XqXB6Phfxd63Jo6b1u9xFZXWpg8B42kUGm2rKF1yU1G7orgCNWuxroDd7GE1SvK/DsWTkii81pV7XQEjXsUJmD+z8lDIB9dBO2sFwHUEzCVAsW4D6bOS/K+DXLDi70JDna1EVwET9u80TUrK/9ZRtUadrURXAfOBqrUbSvS/DtXUYGcr0UWEZB2UOizqMHxSoeu1CwxdPGm6MB2p1TT9thHYVc9RxdV4KBU3e1kVtNVKk20FTMNNuXpOSb1vTSjnuNHW4TZvaCPg3npPNkjJ/tehmE5bhYxEsi7bCFhdvFByBsKh/htplyVnuFIF7BbBVgb7ULL/dfAb1a0SWkuyqqlTfubo2w6yAV/XHhuzk+EBy7MgYBvQ3MXYi1IEXEL0hSH8LzXKEMr5avuoug2BkN1sEO4/bP2fXPjgN0wbNBddoyMlD3zUyhDwF7Y+RNZzi+1tW4r1a+sHxscyppeTjCzCCVsPvueDlu90+1TICQejcEzARN97TB+i3FvWDURAlH3Dxrss830fr7au5Fg7rQtfWqCuRKwRV4L3hS65UYRLPd6fL7anbFwx8FnPVp/NidOlJnApY56DeeFYBCb6qpf953JM9E1tRCFcRPOadbMIrpr7MbuV9bhgt6qtd4Hv/sRi+32L9/BZROHcCmK3hXKtX1lDFA4JWH3MAzDuF/GmVlrH2z5v6UJzjbCHqs86kfBZnBT4549rW+rnUcc41Vpw0py1vApid+Fba1irLiTguy3/yjoh2oiXA80l++2E1yJWWvlPWPqJEcMtIXDO0qwKAiYapzT2ShAxhbO9DdImASPcu00XDuy7liYwBPOkhe3CmOtmIOaXbFmBPXT5Jxq/aGldxxz806ZtJ/gN1+oPNvlbuvJUo6/zvPclvBahPGfNQ/iOVc//1cZbN8MtI8DGyfJf80cfTjh+J0Eo1vN2uPp7b5tuag0vvE/ATRFYtfHGwSfypjTYsAznAs9TNxi/uemVilxEjn3XFy3tb+VY1T0FBPy/+oM+ATNHSXXMwKsWb+DEPCER/BXLbzxBLKtAbx4ROXbsOBGeNU322QhflFW1D0TLWLX1mHh5P3bhfssPhMn34zd84Hn+88X2zmJ7zMK501OBv5E7+2yELwIr2geiZsoB4fLZJF4uwSrLDby+2F5oeA6BvmthVDMT+2xEvScO+6DofVO6iTngvgPmfLPSWhl8V76zzy7wG2MWgfe9anoQcPeUcqiL9Yjp1XrAOsRGmtEIesXzOJH7X5anZYhBlgW74MssIOJYduI+07QSe2xE3UKodV6k5Hs5wE96Hm+TsciZUGaBK1NIxIr5YYZXfuX+s2ohiMZqjTd6o0Li5cA83/Bcm/EROcNvaLJQDEIKpcw4iduMr8gBdLqr27qAlSD6xlJmjCbzjWugwVbS/Dh+iy8PjHifi7yXfag2BWl3/ZVV0TJ0UikCx0RIvvNlz+Oug6I0fmF+T/sfW+6nkM8nioc6SnIDG7Hjg1c9sJL/TUmbMZb2fIf3KdPkaRFoU9bCoTQAftcHOwuBkJWib8y3kXXwWYeuszJUQKC+bAv7IjZHTqlmxq4PdgJWyzyEvC/Rx3c5VF3Uuy34Wd8i4HR+hBp07B+lIQQ79vfA6n9EiE2VIW3msw4l+t4m+K11MbqZJk3w+l+bDjtB1wlYYVVNRyzz8HrDe6YQfR1u/HKdWBRWKku1JwIPuWZynxBJQykfrIMv+q4zu1cVsi2+KBxqqLFvVU70nR5jNQ8csw/nGt4zpejraIrCpTTmdhtxSv431njzRZcped86vgFK7KMSbASZswMIWMU+QMg+vN/w+ilGX0dTob9Qp4VSEfBtpQgc6+70zSieovet47MEodnXSlXet5UicGyn+uzDFCqyx/CdxLGB7A+YBgeUInCoAccBqfu6UteDa4tv/Tj2VUjEKhF4R8Aqy2WFinj4ou8UqrGn4rsShdJpKqvfSwk4JMjPWr5+aviuXqHyWSpXri0VAcd26Ceex2YB38K3NnRKIe7ckUmjxWqAzRE4jE+MH0XeI5FKU7IQIXzRZAoLuqSyWurVEYvA61aJHwMZD9z2cjZnH/bjmzt4oeXrc2NLqReuiTn6puHbJ32t8bExShCwj1nA+ylyn5Qq4JmJUKqA1ZeXGoIi90kJAm7bOJkqvn0i39hFwDctf2Ll/9u8fqq0XSGp64pKY3JTRcCx2l2+wSpzFL5FkdF3wQ0VCxETY5eu0inhG3nWpXczOxDwdcufmBh/6nks1lU6JXwCjnW1KwSAGyoWAkI71BdN3rcZh0/Ax1u+PkdkPDD8O/Bc2/GuU8MnyNBsFQn7YFUEVrAQ8EngOd9ERCL23JBbirEu4Ni8N5WTf0fAN0yD2GXNd0CUSoYORdNs7RCfmAZSEdg3722VtrNvp4LvJI4VL5Eps6oUgWMTEX2zb2NFPEqnqdhLKAIrtR2uuwis0pCL1TPwHZhYKaWS8VWojxV7UbJdux0ZKjbin5Hnu1RkLJWm6Bsr9qJUpd3UBExmIVZdsW1d3FLpUqnzPdPpwdwj4GumQ8xGzFG4uUp9bDVSJfuwo1m1CAzs5JAYm+rivmzTwbe8GNG3lOwDfM8/B1b/IwJiDEWKUBSeQu9c1zVCfJYjZ3aC7uqM5HtNZ4A7Xje04tA6y02p03V5Md/7cmXfMltwxXR4z8LRFIH+yfM4B6hkK/GC+UUYW5ZMLfruttlWK1NyX2mxF3Z4qEXNypR0fHxae5xIxKKOD1pZYJF8Jyf7KFalnsXQlWaxXDaPheD+j02LVy0sYqzEg+Zv9GElSik/xdjn057HsQ6xRc2Jvs+aFtiHPWk0oDdOqTEHrMgZW439zYbnWFpVZdhgCH7D2YbnWE86JF723UumxXVbyZrVi1vz/9tMBy57ePfTgde4we71UVm8j5wyqSXVRp0T7xee57ANT0Xez7K0agOeOG67HrheFw3xKh7MFDvAZdKXXuL3vmV6dgLbgHh93pVc+IuR9yN+xXYAV41dAdfTZjyhMrBnFRohsZ42/LJPpLzvEdPqbqbBxlXHJ14muMbEC2dND0ZO7uk19q2PgaiVbASkWAl4bLG9s9g+9zz3TvV3Yn9jk3CyIc6mVCDi5Wpyu4XB9yqOleYYX119wFdaVdVGQCwrAYiA6NM0tphGDyLIrT4ueW9sUFO+1ok3VhZVMevg2GMfwBeBCdNHTLPwNQ01xBk6AQ8vtt/Ycmf4eqeIwtgJhJLDon8u6tIZ0ZSr5aT9u8UjL74Xu6XUaeVAl9/WH2xaYkvRRkCbzMKvqtum6fcfV38L0Ry38YWMcLmi/NbCJQLINqR43lDGQoF99gGaoqyyjYA2Yx4YJP9HC+eE+XuMvyAKDm0t3Pjl1yxeE+5NS1vM0TVUlasV/d88/RQhm8AOUozCDi7/eMIUEXNgadikjIdFMFyyWbqqLzG7EXZE/JQRc1xh/mJpywDEPL8Cu4N36oQEjFe8y7RpI2JARLTwU3voTnm22GchKE4Y8rhYgzazIDhhsAuxcb2rn6UuXvhmsX3neyIkYJ671/RXMeLy/6G1g2hMo6hrV7PzzE7MF1a2LoNm3BjnZ6zd4itKQySboPH2ZdOTMXHeUW3qdBm4w4HHH+NHNzVmoqtwgaj7iOlD5P2m6cnYAPbLVgZdZmIQRemSJdVGNmDMle/x1zTQuHKQZeiy5FUps0+CGkyxB/jgw6bNGWseldYGNyuayIx/7WuiKJH2AVt+zyesnzXaGMgTK0OQO8HoCykCJld8j2mDQD61/uEy7Rph3P/M0tYgxs6csFvpuSEGEp00/ZnYu+N+m0htoJUQhclGjGkD6kLmJBpr9UtOKsXBOqtEoy8ctDTwIeoCJkKOKeBNrkGhnjaDpPZX6ixkwvh3ps2UKlWq/1a0llSrpM00es4IxbHCjhKiUirqvzU5+9VGwNdNO61Gg2YKhU3US8peshaVotoWMkHAKvWEfUxh4RflkxRttbKqbQWMhYi2DDNmChFY+SQl+rYKkF3HOaiOVON7f2Bll5b6iWmSlDar07UWGh+k2KCLLVOgjuoVBi11al91FTAm+5JpUnI6TbXruFXDbZV1qlFyxigVxnaUHIFVlsdaBQ11zm6tO9aXcRJ3m96YYcZFlOaDsUcnTQusA1OFOhdYX7cesKqVKDEKK/pfZhmvtTpAHwWtL5teB0eJPlhNwGhm7eEJfVVkb52/2zAl5oOV8r9opZeg16d3VfPDJflgJf+7tu9dpc81MfhCF00H9dkKqyhdUehD6G1VrL4XdaFyikqjTjHl1ISKp0cbvZa1GmJVIr6kQqOupAiskFVBE70Ht6GW1SI9knsnB1N+Sli9k3l4uQuYqPutDcCQ68JRwCP3NTdKiMK5Zx/QwCDihSEFTGuTCJdzeq2E8cE5N+A49hdtQA0MvTJn7iIuIR+c62/gmHPsB12He4ylZfkBuYr4vGnXDkupQ7EJRhEvjLU2cs4iTimpmis5WqDRxAtj95rRW3fU0utRjIHqLI0ci1bTYKPxPlqg2rZxwRNfqT43FxFfsbQVjnIjt0UKSZsO2mDzMbaAHfTYEf1zmVdHBKZWmcpih6wTl7IuxljQSYF4R59mtikBg+voyEXERDNOqjHLT3UB8b5g+XDJNjh8YJMCBkSMbzpkeYxiIyWFkO+3PNeJe876KRPbB67EwkZLjuUy9JETiUbUWFmRFCjOd6a6HauqpA8GHdFjmFNjbdRMQ4icxu7yXVjO4IjN5IybgZNFSnTTFqIOloIdgy9WX1ymNLAMzu9mUxMkV5FwYlFUW3mdupIgsPQ6EL0vcovADpcv5naOxpvDRd1sKzEpCIOTDF+sXiFejWyj7ipKkQ0B08jLKVNRIm5VeIkV7RUvzaUsvpgbrsAeeV2ZEgmq3nK2Ff2CaNVqe+yg3jiahbweCJeom7XPDVFK634WcjvkhesoLT3lhMzYirmxtxdJjxuj5Pzq4WrLafD8JiAdxvBVsgrFCNcxhQ4CBIyQpxSVibZEWoSrWIQ8man1cNGrd7uVKebJiHaVKXfRIuZD1a2qzWAstbMIkxHtKvMYgyXb1YagD1q+gsbD4mXJHly1Aj1tW2YB+8FeuImnB238SajYAUT6fe128oKtMwu4HU7Y29V9ti3PbdN+vWm3RnU5Qd6sbm9Uj81CbcEPW0jLf8N966oAAAAASUVORK5CYII=)![图标](data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAALEAAACwCAYAAABAdY9gAAAACXBIWXMAACxLAAAsSwGlPZapAAAAAXNSR0IArs4c6QAAAARnQU1BAACxjwv8YQUAAAUBSURBVHgB7d3BcRs3GMXx5/iUU5wO0EHUQZAKpA7EVGCnAjEVSB1QriBOBbQrsFLBsgPrmJyURUCOEpkClrJi7gP+v5lvRjPigVw8YrFLACsBAAAAAAAAAAAAAAAAAAAAAAAAAAAAwDG8EGpejXU+1tlYYVvHdDPWZqx3Y33Y/g3sFcZajXU381rp+F8szFDqeT9p/gHe1TDWiYCtC/mE92GdC91L416XwO6rdPagR+5YUD4tuwT2sRqUL0a78VLYuRwryl8K8F9jvVcnuMWWBeUerBW3Y32vTnwjJFFtSb1xVCcIcXaq9pypE4Q4C2pPUCcIcdbi1fx36gQhzoJgixDDHiGGPUIMe4QY9ggx7BFi2CPEsEeIYY8QtztRJqijSUC9imOt5TXh/Sm1Fqs9mhPUR3gf1kr8vN6EKK9VzM9dgwiytQt5Be7/rHM1pJflSRdjLfU0G83XKz19GulirLeChRTgQ3qp9VivlS+GHOYZ75Yipff8UR33yK06ZB+JK7UxXgxjXWvaZ2afipkLmnYRt1a7y5MG1T9/ek1X+1Q4mXJqvVLbUjivVT8Ol8LsLFRvuKX6sVT9eERhVmqn0aX6c636sAozsRCNtU8aWtS+3FGYhVpDBfUrii/47EUxjKi5VvkYcafiyFaiF66JKh+jN8JRlW6rrYSdNGwoBTkdqyB8dek0WGqYbjbYmyD1trVbbqlDYGjxlUUx1psq/dR8N6GWMtDS8qTSHIDbbSHbTHzdjzLQUohLPe2N8G/pC72Z8LogAy2FOAhdYrUz7BFi2CPEsEeIYY8Qwx4hhj1CDHuEGPYIMewRYtgjxLBHiGGPEMMeIYY9Qgx7hBj2CDHsEWLYI8SwR4hhjxDDHiFGicVeHYQYJRaPCCPEeMxGeRvY2SPE2CftmPSTGE7A2O+a95NU/4MQwx4hhj1CDHuEGPYIMewRYtgjxLBHiLHPDzJ6UA8hxj7pcWm/yQQhxmPiWOcyQIhRspABQoySIAOEGPYIMewRYtgjxLBHiGGPEMMeIYY9QowSForC3o0MtBTiTeF/NjOyZuZXGWgpxKVTHyH+XKj8/xcZLdtvRZo+eFcognwvqnyszoSjSCEtNcxC2Hmjx4/TJ5lpbTixKfz/VNgpHYsPwlFdqdzDMKTIY+HSGctiInzLosoNtBRWKh+jIBzdR5V746B+nagc4HfCLJQuWlKt1ac0lBpUPjZRmIUpjXWp/qTVy3y5jSxUbrBUF+rHSvXjEYTZST1LreFa75HTWanWA6e6EmYpKF/I1RpwUJu9UFR9WLX7/Nx6nLGoeiPuaqU2whw17SzE3RojtbsV+y5wXiuHwaGHSu8xKo/xp4Z3V03MkXihPiz1ZRdyG81T0NP9LJNHfOHeoT1yq5WGEMxSM5Z+sRrkFbrnrEGMgZsQlE+jLsF7rkq30bgL0ZioPnrltfg5uXm1FSGuNYjwdsUlmIf2wF1gyT7sEWLYI8SwR4hhjxDDHiGGPUIMe4QY9ghxthFsEWLYI8RZi/uP/aFOEOLMYkf0A7GbT2fSPNspK6OdZrB146WQ/DnWt2pn6mJaitXNcAL3WumNB6FrUV6BfVjsI4F/uK6KTgE+EbCVliwN8glweq8EGJ8Jmv+q6NT7LtX5KuZedgD6EkF5rHy6/fuYPd7ttt4r39t+K5NH1wIAAAAAAAAAAAAAAAAAAAAAAAAAAABAe/4GxaxSlSilyUkAAAAASUVORK5CYII=)![图标](https://developers-watch.vivo.com.cn/static/watch-square-plate-d89f6442fe3adca119bc9b5e6a3f136c.png)![图标](https://developers-watch.vivo.com.cn/static/pages.component.basic.image-animator.main-5d229b1cbbc6d54fdea91553c384373c.png)![图标](https://developers-watch.vivo.com.cn/static/watch-disc-fde8052172537108db7407026bd957d7.png)![图标](https://developers-watch.vivo.com.cn/static/pages.component.basic.image-animator.main-5d229b1cbbc6d54fdea91553c384373c.png)上一篇[svg-container](/component/basic/svg-container/)下一篇[animated-vector](/component/basic/animated-vector/)[属性](/component/basic/image-animator/#属性)[样式](/component/basic/image-animator/#样式)[事件](/component/basic/image-animator/#事件)[支持如下方法](/component/basic/image-animator/#支持如下方法)[示例](/component/basic/image-animator/#示例)![vivo官方邮箱](https://zhanstatic.vivo.com.cn/wukong/img/f8d9770e-80da-43bc-9a6b-a47ac2d1f321.png) 官方邮箱发送邮箱![vivo微信公众号](https://zhanstatic.vivo.com.cn/wukong/img/f3d7a31c-8880-4918-9e80-0bbb6e571081.png)微信公众号扫一扫
