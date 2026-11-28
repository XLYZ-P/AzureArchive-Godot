#!/usr/bin/env bash
# 跑全量 headless 测试。会自动刷新 class_name 全局缓存。
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
cd "$ROOT" || exit 1
python3 scripts/gen_class_cache.py
# 真实 .aap 样本不入库：缺了就按 SOURCES.sha256 拉取（无网络时测试会因缺样本失败）
if [ ! -f fixtures/aap/sample_kei_01.aap ]; then
  echo "[test] 缺失真实样本，先运行 scripts/fetch_fixtures.py ..."
  python3 scripts/fetch_fixtures.py --quiet || echo "[test] 警告：样本拉取失败，相关用例可能失败"
fi
exec scripts/godot.sh --script tests/run_all.gd "$@"
