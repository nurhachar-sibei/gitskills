# -*- coding: utf-8 -*-
# ============================================================
#            Git 常用命令速查手册（配合《Git教程.md》使用）
# ------------------------------------------------------------
# 使用方法：
#   1. 选中需要的命令行，直接复制粘贴到 Git Bash 回车即可执行；
#   2. 行尾 # 后面的内容是注释，bash 会自动忽略，整行复制也安全；
#   3. 带【】的是占位符，执行前替换成你自己的信息；
#   4. 本文件是命令笔记本，不是用来运行的 Python 程序。
# ============================================================

import numpy as np
# ============================================================
# 0. 初次安装后的配置（只需配置一次）
# ============================================================
git config --global user.name "【你的名字】"
git config --global user.email "【你的邮箱，建议与GitHub一致】"
git config --global init.defaultBranch main   # 让新仓库默认分支叫 main（可选）
git config --global color.ui auto             # 命令输出显示颜色
git config --list                             # 查看全部配置
git config user.name                          # 查看某一项配置


# ============================================================
# 1. 创建仓库 与 日常提交（使用频率最高）
# ============================================================
mkdir learngit                                # 新建目录
cd learngit                                   # 进入目录
git init                                      # 把当前目录变成 Git 仓库

git status                                    # 查看仓库当前状态（没事就敲） #imp
git add readme.txt                            # 把指定文件加入暂存区  #imp
git add .                                     # 把所有改动加入暂存区  
git commit -m "【提交说明，写清楚做了什么】"    # imp
git diff readme.txt                           # 查看工作区与暂存区的差异
git diff --staged                             # 查看暂存区与最新提交的差异
git diff HEAD -- readme.txt                   # 查看工作区与最新提交的差异

git log                                       # 查看提交历史（按 q 退出）
git log --pretty=oneline                      # 单行模式查看历史
git log --graph --pretty=oneline --abbrev-commit   # 带分支图的历史
git reflog                                    # 查看命令历史（找回丢失的commit）


# ============================================================
# 2. 撤销 与 版本回退
# ============================================================
# —— 改乱了但还没 add：丢弃工作区修改
git restore readme.txt                        # 新命令（Git 2.23+）
# git checkout -- readme.txt                  # 等价的旧命令

# —— 已经 add 进暂存区：先撤出暂存区，再按上面丢弃
git restore --staged readme.txt               # 新命令
# git reset HEAD readme.txt                   # 等价的旧命令

# —— 已经 commit 但还没 push：版本回退
git reset --hard HEAD^                        # 回退到上一个版本
git reset --hard HEAD~3                       # 回退到上 3 个版本
git reset --hard 1094a                        # 回退/前进到指定 commit（id 写前几位即可）
# 注意：--hard 会丢弃未提交的改动，执行前确认不要了！

# —— 已经 push 到远程：用 revert 生成反向提交（不改写历史，安全）
git revert 1094a                              # 抵消指定提交的改动

# —— 删除文件
git rm test.txt                               # 从版本库删除（之后还要 commit）
git rm --cached config_local.py               # 停止跟踪但保留本地文件


# ============================================================
# 3. 远程仓库（GitHub / Gitee）
# ============================================================
# —— 首次配置 SSH Key（只需一次）
ssh-keygen -t ed25519 -C "【你的邮箱】"        # 生成密钥，一路回车
cat ~/.ssh/id_ed25519.pub                     # 显示公钥，复制到 GitHub/Gitee 的 SSH Keys 设置里
ssh -T git@github.com                         # 测试与 GitHub 的连通性

# —— 本地已有仓库，关联远程并推送
git remote add origin git@github.com:【用户名】/learngit.git
git push -u origin master                     # 首次推送（-u 建立跟踪关系，只加这一次）
git push origin master                        # 以后每次推送（默认分支是 main 就换成 main）

# —— 远程已有仓库，克隆到本地
git clone git@github.com:【用户名】/【仓库名】.git

# —— 拉取别人的最新提交（多人协作：先 pull 后 push）
git pull
git pull --rebase                             # 推荐：拉取时用变基，历史保持一条直线

# —— 查看 / 删除远程库关联（删关联不会删 GitHub 上的仓库）
git remote -v
git remote rm origin

# —— 同时推送到 GitHub 和 Gitee（双远程备份）
git remote add gitee git@gitee.com:【用户名】/learngit.git
git push origin master                        # 推到 GitHub
git push gitee master                         # 推到 Gitee


# ============================================================
# 4. 分支管理（Git 杀手级功能）
# ============================================================
git branch                                    # 查看分支（* 号是当前分支） #imp
git switch -c dev                             # 创建并切换到 dev 分支（新命令）#imp
# git checkout -b dev                         # 等价的旧命令
git switch dev                                # 切换分支（旧命令：git checkout dev）
git branch dev                                # 只创建不切换

git merge dev                                 # 把 dev 合并到【当前】分支 #imp
git merge --no-ff -m "merge dev" dev          # 禁用快进合并，保留分支历史（团队协作推荐）
git merge --abort                             # 合并出问题时放弃本次合并

git branch -d dev                             # 删除已合并的分支
git branch -D feature-x                       # 强制删除未合并的分支（确认不要了再用）

# —— 参与远程 dev 分支的开发
git switch -c dev origin/dev                  # 基于远程 dev 建本地 dev
git branch --set-upstream-to=origin/dev dev   # 手动建立本地与远程分支的跟踪关系

# —— 多人协作标准流程（背下来）：
#   1) git push origin dev  推送；
#   2) 被拒（rejected）就先 git pull 拉回远程新提交，本地合并；
#   3) 有冲突就手动改文件（删掉 <<<<<<< ======= >>>>>>> 标记），
#      然后 git add + git commit；
#   4) 再 git push origin dev。


# ============================================================
# 5. 工作现场暂存 stash / 复制提交 cherry-pick / 变基 rebase
# ============================================================
git stash                                     # 把未提交的工作现场藏起来（去修bug前用）
git stash list                                # 查看藏了几次
git stash pop                                 # 恢复最近一次现场并删除记录
git stash apply stash@{0}                     # 恢复指定现场（不删记录）
git stash drop                                # 手动删除一条 stash 记录

git cherry-pick 4c805e2                       # 把某个 commit 复制到当前分支（master修的bug同步到dev）

git rebase master                             # 把当前分支变基到 master 最新提交上
# git rebase --continue                       # 解决冲突后 add 完继续变基
# git rebase --abort                          # 放弃变基，回到之前状态
# 铁律：只对还没 push 出去的本地提交做 rebase！


# ============================================================
# 6. 标签管理（发布版本用）
# ============================================================
git tag                                       # 查看所有标签
git tag v1.0                                  # 给当前分支最新提交打标签
git tag v0.9 f52c633                          # 给指定 commit 打标签
git tag -a v0.1 -m "version 0.1 released" 1094adb   # 附注标签（正式发布推荐）
git show v1.0                                 # 查看标签详情

git push origin v1.0                          # 推送单个标签到远程
git push origin --tags                        # 推送全部本地标签

git tag -d v0.9                               # 删除本地标签
git push origin --delete v0.9                 # 删除远程标签（先删本地再执行这条）


# ============================================================
# 7. 忽略文件 .gitignore 相关
# ============================================================
# 用法：在仓库根目录新建 .gitignore 文件（本身要提交），每行一条规则，例如：
#   *.class          忽略所有 class 文件
#   __pycache__/     忽略整个目录
#   .DS_Store        macOS 系统垃圾文件
#   .idea/           IDE 配置目录
git check-ignore -v dist/app.js               # 排查某文件被哪条规则忽略了
git add -f config_local.py                    # 强制添加被忽略的文件
git rm --cached config_local.py               # 已提交过的文件加忽略前，先停止跟踪


# ============================================================
# 8. 配置别名（偷懒神器，敲一次永久生效）
# ============================================================
git config --global alias.st status           # git st == git status
git config --global alias.co checkout
git config --global alias.ci commit
git config --global alias.br branch
git config --global alias.sw switch
git config --global alias.last "log -1"       # git last == 显示最近一次提交
# 终极日志别名（彩色+分支图，配好后用 git lg）：
git config --global alias.lg "log --color --graph --pretty=format:'%Cred%h%Creset -%C(yellow)%d%Creset %s %Cgreen(%cr) %C(bold blue)<%an>%Creset' --abbrev-commit"


# ============================================================
# 9. 每日工作黄金流程（最常用的 6 步，形成肌肉记忆）
# ============================================================
git status                                    # 1. 看看现在什么状态
git add .                                     # 2. 把改动加入暂存区
git commit -m "【说清楚这次改了什么】"         # 3. 提交（小步快跑，勤提交）
git pull --rebase                             # 4. 拉取远程最新代码（多人协作时）
git push origin master                        # 5. 推送到远程（分支名按实际换）
git log --oneline -5                          # 6. 确认刚才的提交
git reset
