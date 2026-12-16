# 构建 墨评 独立程序

macOS 桌面构建需要 macOS 13+ 与 Xcode Command Line Tools。当前实际分发目标是 Apple Silicon；没有声称已提供 Intel 或 Windows 桌面安装包。源码和安装包分开，程序包内含运行文件，私人数据保存在用户目录。

## 编译源码

前提：Python 3.12、uv；本机评分需另装 Ollama 与指定模型。macOS 原生 OCR 构建需要 Xcode Command Line Tools。

```sh
uv sync --frozen --no-dev --python 3.12
```

## 准备运行时

准备一个可重定位的 Python 3.12 运行时副本，例如 uv 的 python-build-standalone 安装。不要复制开发虚拟环境；以下只安装到你创建的运行时副本。

```sh
uv pip sync --python /path/python-copy/bin/python3 --target /path/python-copy/lib/python3.12/site-packages requirements.desktop.lock
python3 desktop/prepare_runtime.py --output /tmp/new-runtime --python-runtime /path/python-copy
```

构建器保留 CPython、组件与依赖许可，不打包模型、用户数据库、配置或访问文件。

## 打包与验证

```sh
python3 desktop/build_app.py --runtime /tmp/new-runtime --output /tmp/new-apps
```

两个输出目录必须不存在；构建不覆盖旧安装或数据。正式构建要求 Git 干净，运行清单绑定当前提交；本地未提交预览需显式 --preview。

程序包包含「帮助 → 使用指南」，可以离线查看操作步骤和存储位置。复制到新目录后，用最小运行环境启动，检查源码目录不在运行依赖内；桌面与390px窄屏分别核对。

源码检查：

```sh
uv run --frozen --extra dev --extra retrieval --extra kafka pytest -q
```

本地构建仅作临时签名；没有 Apple 开发者签名/公证承诺。发布需附运行时版本、源码提交与 SHA-256 校验和，第三方许可随实际运行包一起保留。

运行包从实际 Mach-O 部署目标计算最低系统版本，当前 Apple Silicon 包最低 macOS 15.0。orjson 原生库最低15.0；OCR 显式以13.0为目标编译。具体下载以 source-manifest.json 与应用信息为准。本机验收不等于其他系统版本已实机验收。


## 完整回归

在空闲的本机回环端口启动一次性 PostgreSQL、Neo4j、Chroma 和 Kafka。使用合成资料，测试结束后移除这组服务和数据卷。GitHub 的 Linux 检查执行全部测试并核对跳过数，macOS 另行检查本机启动和桌面打包。

```sh
set -eu
uv sync --frozen --extra dev --extra retrieval --extra kafka --extra language --extra postgres
export COMPOSE_PROJECT_NAME=inkwise-check-$$
trap 'docker compose -f deploy/compose.integration.yml --profile kafka down -v' EXIT
docker compose -f deploy/compose.integration.yml --profile kafka up -d --wait --wait-timeout 120
.venv/bin/python scripts/wait_test_services.py
INKWISE_RUN_LOCAL=1 INKWISE_RUN_INTEGRATION=1 INKWISE_RUN_KAFKA=1 .venv/bin/python -m pytest -q -rs
```
