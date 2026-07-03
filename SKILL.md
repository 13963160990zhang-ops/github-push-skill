---
name: github-push
description: GitHub 仓库推送工具，支持 git 初始化、提交推送、创建远程仓库。当用户提到推到GitHub、上传GitHub、github push、推送代码、git push、提交到远程仓库时触发。首次使用需先完成 gh CLI 安装和 token 认证，详见 references/setup.md。
---

# GitHub Push

## 使用前确认

1. 推送目录：请告诉我要推送哪个目录
2. 远程仓库：如果尚未关联，请提供 GitHub 仓库 URL
3. 提交信息：本次提交的内容摘要（可选，默认 auto commit）

## 工作流

脚本路径：scripts/github_push.py

### 场景1：首次推送
python scripts/github_push.py init DIR REPO_URL
python scripts/github_push.py push DIR MSG

### 场景2：推送更新
python scripts/github_push.py push DIR MSG

### 场景3：创建新仓库
python scripts/github_push.py create NAME [public|private]

### 场景4：查看状态
python scripts/github_push.py status DIR
python scripts/github_push.py auth-check

## 首次使用配置

如果 auth-check 显示未认证，请按 references/setup.md 完成配置：
1. 安装 gh CLI：winget install GitHub.cli
2. 生成 Classic Token（勾选 repo scope）
3. 认证：gh auth login --with-token
4. 验证：gh auth status
