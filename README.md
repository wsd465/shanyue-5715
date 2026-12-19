# 山月 · 墨水屏阅读器

[60 秒审片](https://github.com/wsd465/shanyue-5715/releases/download/v1.0/Shanyue_60s_720p.mp4) · [1080p 母版](https://github.com/wsd465/shanyue-5715/releases/download/v1.0/Shanyue_60s_1080p24.mp4) · [六镜联系表](https://github.com/wsd465/shanyue-5715/releases/download/v1.0/Shanyue_Contact.jpg) · [完整发布页](https://github.com/wsd465/shanyue-5715/releases/tag/v1.0)

## 恢复可编辑工程

下载 [v1.0 源码包](https://github.com/wsd465/shanyue-5715/archive/refs/tags/v1.0.zip) 并解压。准备 Python 3.11 或更高版本，预留至少 23 GB 空间，在 restore.py 所在目录运行以下命令。

~~~text
python restore.py ./restored
~~~

程序自动下载 323 个分片、合并 13 个 ZIP 并校验 1,514 个文件。中断后可以重复运行同一命令。完成后进入 restored/BB-0561，使用 Blender 4.5.3 LTS 打开工程。离线恢复步骤见[解压说明](解压说明.txt)。

## BB-0561/2730 · 《山月》墨水屏阅读器

商业广告类 · 材质与光影特写 · ClawHunt #5715 · v1.0

| 项目 | 交付规格 |
|---|---|
| 软件 | Blender 4.5.3 LTS |
| 帧率与分辨率 | 24 fps，1920 × 1080，横屏 |
| 时长 | 60 秒，1,440 帧，六个连续镜头 |
| 外部后期 | 无外部剪辑、合成或调色工程。剪辑用 Blender 序列编辑器，FFmpeg 用于编码、封装及核验 |
| 渲染 | Cycles，最高 20 采样，自适应采样，AgX，RGB 16 位 PNG |
| 绑定与仿真 | 机身、左右翻页键骨骼。每镜独立动画相机与内嵌刚体缓存 |
| 声音 | 48 kHz 立体声，配乐、音效和混音分别提供 WAV |
| 交付方式 | 323 个分片，由 restore.py 自动重组为 13 卷并解压 |

## 镜头索引

| 镜号 | 时间 | 成片帧号 | 画面 |
|---|---|---|---|
| SH010 | 0–10 秒 | 1–240 | 相机绕阅读器一周，扫光从左框移向屏幕，再从右框滑出。 |
| SH020 | 10–20 秒 | 241–480 | 镜头沿黄铜侧键推向上角，掠过石墨边框、亮边和屏幕接缝。 |
| SH030 | 20–30 秒 | 481–720 | 从《山月》两列短诗向下掠过山林，落在水面小舟上。 |
| SH040 | 30–40 秒 | 721–960 | 沿接口和扬声器开孔移到翻页键，右键压下后回弹。 |
| SH050 | 40–50 秒 | 961–1200 | 机身抬升翻转，镜头反向绕行，展示侧边、背壳细砂和月轮刻纹。 |
| SH060 | 50–60 秒 | 1201–1440 | 机身从侧面转回正面，落回展台。相机在末两秒保持全景。 |

## 审看片与工程入口

按[恢复说明](解压说明.txt)完成校验后，在 restored/BB-0561 中打开以下文件。

- 正式成片 `07_output/Shanyue_60s_1080p24.mp4`
- 轻量审片 `08_preview/Shanyue_60s_720p.mp4`
- 六镜联系表 `08_preview/Shanyue_Contact.jpg`
- 场景剪辑 `05_edit/Shanyue_Scenes.blend`
- 权利附件 `02_assets/权属与授权附件.md`

图序剪辑依赖全部 1,440 张渲染图。详见[验收记录](BB-0561/验收记录.md)和[交付说明](BB-0561/交付说明.md)。

分片核对说明

13 个 ZIP 对应 parts.json 中的 127 个原始分片。其中 76 个可直接下载，另 51 个拆成了 247 个小文件，合计下载 323 个文件。segments.json 记录每个小文件的顺序、长度和 SHA-256。请保留两个清单，恢复工具会先核对小文件，再核对原始分片、ZIP 和项目文件。
