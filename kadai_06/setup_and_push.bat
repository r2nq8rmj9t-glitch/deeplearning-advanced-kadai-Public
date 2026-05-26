@echo off
echo ========================================
echo  画像判定アプリ GitHub提出セットアップ
echo ========================================
echo.

REM ① GitHubのユーザー名を入力
set /p GITHUB_USER="あなたのGitHubユーザー名を入力してください: "

echo.
echo [手順1] Gitリポジトリを初期化します...
git init
git add .
git commit -m "kadai_06: VGG16画像判定アプリ"
git branch -M main

echo.
echo [手順2] GitHubリポジトリに接続します...
git remote add origin https://github.com/%GITHUB_USER%/deeplearning-advanced-kadai.git

echo.
echo [手順3] GitHubにpushします...
git push -u origin main

echo.
echo ========================================
echo  完了！提出URLはこちらです:
echo  https://github.com/%GITHUB_USER%/deeplearning-advanced-kadai/tree/main/kadai_06/photoidentify
echo ========================================
pause
