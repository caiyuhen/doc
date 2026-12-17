#!/usr/bin/env bash
# ===========================================================================
# MedAg macOS 可执行文件构建脚本
#
# 重要：PyInstaller 不支持跨平台编译，本脚本必须在 macOS 上运行
#       （实体 Mac、macOS 虚拟机，或 GitHub Actions 的 macos runner）。
#
# 产出：
#   dist/MedAg.app              macOS 应用包（推荐，双击或拖入 Applications）
#   dist/MedAg                  单文件可执行（命令行启动）
#
# 可写数据在首次运行时落到：~/Library/Application Support/MedAg
#
# 用法：
#   chmod +x build_macos.sh
#   ./build_macos.sh
# ===========================================================================
set -euo pipefail
cd "$(dirname "$0")"

echo "[1/4] 检查 Python ..."
if ! command -v python3 >/dev/null 2>&1; then
    echo "[错误] 未找到 python3，请先安装 Python 3.10+（推荐 brew install python）。"
    exit 1
fi
PY=python3
echo "使用: $($PY --version)"

echo "[2/4] 创建虚拟环境并安装依赖 ..."
if [ ! -d ".venv-build" ]; then
    $PY -m venv .venv-build
fi
# shellcheck disable=SC1091
source .venv-build/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python -m pip install pyinstaller

# macOS GUI 后端依赖：pywebview 通过 PyObjC 调用系统 WebKit，
# 独立虚拟环境里需要显式安装，否则 .app 窗口无法创建。
python -m pip install pyobjc-core pyobjc-framework-Cocoa pyobjc-framework-WebKit

echo "[3/4] 清理旧产物 ..."
rm -rf build dist

echo "[4/4] PyInstaller 打包 ..."
# MedAg.spec 默认产出 onefile 可执行；追加 --windowed 让 PyInstaller 在 macOS
# 上额外生成 .app 包（--name 与 spec 中 EXE 名保持一致）。
python -m PyInstaller MedAg.spec --noconfirm --clean --windowed

echo ""
echo "==========================================================================="
echo "构建完成："
echo "  应用包 : $(pwd)/dist/MedAg.app"
echo "  可执行 : $(pwd)/dist/MedAg"
echo ""
echo "分发注意："
echo "  - 未做 Apple 开发者签名时，对方首次打开需在"
echo "    系统设置 -> 隐私与安全性 中允许，或执行："
echo "    xattr -dr com.apple.quarantine /path/MedAg.app"
echo "  - 正式对外分发建议加入 codesign + notarize（Developer ID）。"
echo "==========================================================================="
