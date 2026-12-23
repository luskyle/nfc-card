# 血管管家 · NFC 下载卡

150 x 100 mm 的 NFC 下载卡设计稿。左侧放置 Android NFC 芯片，右侧放置 iOS NFC 芯片；用户用手机触碰对应区域即可跳转到相应的下载链接。

## 目录

- `output/`：300 DPI 印刷成品（3 张 PNG + 3 页印刷 PDF）
- `src/render.py`：可复现的渲染脚本
- `src/assets/`：App Logo 与平台图标素材
- `links/`：原始二维码参考图（Android / iOS）

## 成品

| 文件 | 风格 |
| --- | --- |
| `output/nfc-card-01-minimal-white.png` | 极简白 |
| `output/nfc-card-02-deep-navy.png` | 深空蓝 |
| `output/nfc-card-03-medical-aqua.png` | 医疗青 |
| `output/nfc-card-print-150x100mm.pdf` | 三页合一印刷 PDF |

规格：1772 x 1181 px，300 DPI，150 x 100 mm。

## 重新生成

```bash
python3 src/render.py
```

依赖：Python 3、Pillow、CairoSVG，以及本机字体 `Alibaba PuHuiTi 3.0` 与 `Arial Bold`。
