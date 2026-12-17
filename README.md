<img src="web/assets/mark.svg" width="56" height="56" alt="" />

# 墨评 Inkwise

[![Build](https://github.com/Chumaniac/inkwise-app/actions/workflows/user-edition.yml/badge.svg?branch=main)](https://github.com/Chumaniac/inkwise-app/actions/workflows/user-edition.yml) [![License](https://img.shields.io/badge/license-MIT-555)](LICENSE)

对照作文原文打分、写评语，导出评阅报告。收到修订稿后，逐条对比学生的修改。

对照两稿时，可从列表直接跳到某一处新增、删去或改写的文字。Mac 版会同时定位两栏中的对应位置。

在线版点击「对照两稿」，粘贴修改稿后逐处翻看改动，点「回到原文定位」查看上下文。修改稿只在当前页面使用，编辑或切换原文后清空，评分与报告仍对应原文。

**[在线批改作文](https://chumaniac.github.io/inkwise-app/)** · [配置 Mac 本地评分模型](docs/local-model-setup.md)

## 下载

[Windows x64](https://github.com/Chumaniac/inkwise-app/releases/latest/download/Inkwise-offline-windows-x64.zip) · [Mac（Apple 芯片）](https://github.com/Chumaniac/inkwise-app/releases/latest/download/Inkwise-macos-arm64.zip) · [Linux x64](https://github.com/Chumaniac/inkwise-app/releases/latest/download/Inkwise-offline-linux-x64.tar.gz)

网页、Windows 和 Linux 版由老师手动评分，作文留在本机。Mac 版还可用本地模型辅助评分。老师确认前，报告标为草稿。

解压后，Windows 双击 `Inkwise.exe`，Linux 运行 `./Inkwise`。使用时保留终端窗口，按 Ctrl+C 退出。

[![墨评的作文原文、评分与教师复核界面](docs/preview/online.png)](https://chumaniac.github.io/inkwise-app/)

## 可以做什么

- 粘贴作文或上传原稿图片。点击待核对的片段，在原文中定位，再对照原稿修改。
- 点评分项直接改分，按回车填写下一项。可从评语跳回原句核对依据。
- 修改分数和评语，保存教师的最终意见。
- 对照首稿和修订稿，记录每条意见是否已处理。
- 网页版支持分次批改。点「导出报告」保存 JSON 草稿，下次点「打开评阅文件」，核对原文后从第一处空分接着填。

草稿包含作文和评语，请保管好文件。原稿图片需单独保存。已确认的网页报告也可以重新打开，复核后才能再次下载学生版。

## 安装 Mac 版

1. 在[发行页](https://github.com/Chumaniac/inkwise-app/releases/latest)下载 `Inkwise-macos-arm64.zip`，解压后把「墨评」放进「应用程序」。
2. 按[准备本机评分服务](docs/local-model-setup.md)安装 Ollama 和评分模型。
3. 打开墨评。首次启动会创建工作区和登录用的 `teacher-access.txt`。评分模型未就绪时，按窗口里的说明准备，再点「重新检查并打开工作区」。

安装包没有经过 Apple 公证，系统可能会拦截。可以用发行页的 `SHA256SUMS` 核对下载的文件，或者改为从源码运行。

## 从源码运行

需要 macOS 或 Linux、Python 3.12 和 [uv](https://docs.astral.sh/uv/)。

```sh
git clone https://github.com/Chumaniac/inkwise-app.git
cd inkwise-app
uv sync --frozen --no-dev --python 3.12
.venv/bin/python scripts/start_local.py --no-open --start-model
```

终端会给出本机访问地址。`--start-model` 只启动已安装的 Ollama 服务，不会下载模型；模型的准备方法见[准备本机评分服务](docs/local-model-setup.md)。

检查环境是否就绪：

```sh
.venv/bin/inkwise doctor
.venv/bin/inkwise teaching-check --directory teaching --json
```

## 系统要求

| 用法 | 要求 |
|---|---|
| 浏览器试用 | 当前版本的 Chrome、Edge、Safari 或 Firefox |
| Mac 版 | Apple 芯片，macOS 15 或更高 |
| 源码运行 | macOS 或 Linux，Python 3.12，uv |
| 本机评分 | Ollama；默认模型 Qwen2.5-7B，下载约 4.7 GB |

## 数据保存在哪里

工作区在 `~/Library/Application Support/InkwiseK12/workspace`（macOS）或 `~/.local/share/inkwise-k12/workspace`（Linux）。程序只监听本机地址。`teacher-access.txt` 是登录凭据，不要上传或分享。

内置 13 套练习用评分表。正式评阅请按学校的评分标准核对。

## 文档

- [使用说明](docs/user-guide.md)
- [准备本机评分服务](docs/local-model-setup.md)
- [改用 DeepSeek API 评分](docs/deepseek-api.md)
- [首稿与修订稿](docs/writing-revisions.md)
- [隐私与数据](docs/privacy.md) · [备份与恢复](docs/workspace-recovery.md)
- [排错](docs/troubleshooting.md)
- [练习环境与可选服务](docs/quickstart.md) · [部署与运行](docs/operations.md) · [进阶功能](docs/complete-workflows.md)
- [教学资料包](teaching/README.md)
- [构建桌面程序](docs/build.md)
- [设计参考](docs/references.md) · [第三方许可](THIRD_PARTY_NOTICES.md)

## 参与

提交问题或改动前请看[贡献说明](CONTRIBUTING.md)；安全问题见[安全反馈](SECURITY.md)。代码以 [MIT](LICENSE) 许可发布。
