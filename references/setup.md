# GitHub Push Skill - 首次使用配置指南

## 前置条件
- Windows 操作系统
- GitHub 账号

## 步骤1：安装 GitHub CLI (gh)

检查是否已安装：
gh --version

如果未安装，使用 winget 安装：
winget install GitHub.cli

安装后重新打开终端，确认 gh --version 可执行。

## 步骤2：生成 GitHub Personal Access Token

1. 打开 https://github.com/settings/tokens
2. 点击 Generate new token -> 选择 Generate new token (classic)
3. 填写：
   - Note: 任意名称，如 bluecode-github-push
   - Expiration: 选择有效期（建议 90 天或 No expiration）
   - Scopes 勾选：repo（完整仓库控制）、read:org（可选）
4. 点击 Generate token
5. 立即复制生成的 token（只显示一次！）

注意：请用 Classic Token，不要用 Fine-grained Token。

## 步骤3：认证 gh CLI

python -c "print(YOUR_TOKEN_HERE)" | gh auth login --with-token

## 步骤4：验证认证

gh auth status

成功时显示 Github account 和 Token scopes。

## 步骤5：配置 Git 用户信息（如果尚未配置）

git config --global user.name YOUR_USERNAME
git config --global user.email YOUR_USERNAME@users.noreply.github.com

## 常见问题

- gh auth login --web 无法使用：用 --with-token 替代
- push 时认证失败：确认 gh auth status 正常
- Fine-grained Token 权限不够：用 Classic Token 勾选 repo scope
