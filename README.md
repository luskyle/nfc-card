# 血管管家 · NFC 下载卡

150 x 100 mm 的 NFC 下载卡设计稿。左侧放置 Android NFC 芯片，右侧放置 iOS NFC 芯片；用户用手机触碰对应区域即可跳转到相应的下载链接。

## 目录

- `output/`：成品与可直接打印的 A4 排版
- `src/render.py`：可复现的渲染脚本
- `src/assets/`：App Logo 与平台图标素材
- `links/`：原始二维码参考图（Android / iOS）

## 单卡成品（150 x 100 mm，300 DPI）

| 文件 | 风格 |
| --- | --- |
| `output/nfc-card-01-minimal-white.png` | 极简白 |
| `output/nfc-card-02-deep-navy.png` | 深空蓝 |
| `output/nfc-card-03-medical-aqua.png` | 医疗青 |
| `output/nfc-card-print-150x100mm.pdf` | 三种风格合一（3 页，单卡尺寸） |

## A4 打印版（210 x 297 mm，每页 2 张）

每页放两张 150 x 100 mm 卡片，四角带裁切标记，底部有打印提示。

| 文件 | 风格 |
| --- | --- |
| `output/A4-01-minimal-white.png` / `.pdf` | 极简白（一页 2 张） |
| `output/A4-02-deep-navy.png` / `.pdf` | 深空蓝（一页 2 张） |
| `output/A4-03-medical-aqua.png` / `.pdf` | 医疗青（一页 2 张） |
| `output/A4-all-styles-3pages.pdf` | 三种风格合集（3 页，每页 2 张） |

打印说明：使用 A4 纸，选择「实际大小 / 100%」，关闭「适合页面」缩放，打印后沿四角裁切线裁切。

## 重新生成

```bash
python3 src/render.py
```

依赖：Python 3、Pillow、CairoSVG，以及本机字体 `Alibaba PuHuiTi 3.0` 与 `Arial Bold`。
