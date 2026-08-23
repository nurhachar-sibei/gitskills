# Git 教程（完整版）

> 本教程参考[廖雪峰的 Git 教程](https://liaoxuefeng.com/books/git/introduction/index.html)的教学结构与顺序编写，面向零基础读者，边学边练。教程中所有命令均在 Git 2.x 版本下验证有效，同时标注了新版本 Git（2.23+）引入的等价命令。
>
> 学习建议：打开一个终端，跟着教程把每一条命令亲手敲一遍。Git 是练会的，不是看会的。

---

## 目录

- [第 1 章 Git 简介](#第-1-章-git-简介)
  - [1.1 什么是版本控制](#11-什么是版本控制)
  - [1.2 Git 的诞生](#12-git-的诞生)
  - [1.3 集中式 vs 分布式](#13-集中式-vs-分布式)
- [第 2 章 安装 Git](#第-2-章-安装-git)
  - [2.1 在 Linux 上安装](#21-在-linux-上安装)
  - [2.2 在 macOS 上安装](#22-在-macos-上安装)
  - [2.3 在 Windows 上安装](#23-在-windows-上安装)
  - [2.4 安装后的身份配置](#24-安装后的身份配置)
- [第 3 章 创建版本库](#第-3-章-创建版本库)
  - [3.1 初始化仓库：git init](#31-初始化仓库git-init)
  - [3.2 把文件添加到版本库：add + commit](#32-把文件添加到版本库add--commit)
  - [3.3 疑难解答](#33-疑难解答)
- [第 4 章 时光机穿梭](#第-4-章-时光机穿梭)
  - [4.1 查看状态与差异：status 和 diff](#41-查看状态与差异status-和-diff)
  - [4.2 版本回退：log 与 reset](#42-版本回退log-与-reset)
  - [4.3 重返未来：reflog](#43-重返未来reflog)
  - [4.4 工作区和暂存区](#44-工作区和暂存区)
  - [4.5 管理修改：Git 跟踪的是修改](#45-管理修改git-跟踪的是修改)
  - [4.6 撤销修改](#46-撤销修改)
  - [4.7 删除文件](#47-删除文件)
- [第 5 章 远程仓库](#第-5-章-远程仓库)
  - [5.1 准备工作：注册 GitHub 并配置 SSH Key](#51-准备工作注册-github-并配置-ssh-key)
  - [5.2 添加远程库](#52-添加远程库)
  - [5.3 从远程库克隆](#53-从远程库克隆)
  - [5.4 删除与查看远程库](#54-删除与查看远程库)
- [第 6 章 分支管理](#第-6-章-分支管理)
  - [6.1 创建与合并分支](#61-创建与合并分支)
  - [6.2 解决冲突](#62-解决冲突)
  - [6.3 分支管理策略：--no-ff](#63-分支管理策略---no-ff)
  - [6.4 Bug 分支：stash 与 cherry-pick](#64-bug-分支stash-与-cherry-pick)
  - [6.5 Feature 分支：强制删除](#65-feature-分支强制删除)
  - [6.6 多人协作](#66-多人协作)
  - [6.7 Rebase：变基](#67-rebase变基)
- [第 7 章 标签管理](#第-7-章-标签管理)
  - [7.1 创建标签](#71-创建标签)
  - [7.2 操作标签](#72-操作标签)
- [第 8 章 使用 GitHub 参与开源项目](#第-8-章-使用-github-参与开源项目)
- [第 9 章 使用 Gitee（码云）](#第-9-章-使用-gitee码云)
- [第 10 章 自定义 Git](#第-10-章-自定义-git)
  - [10.1 让 Git 显示颜色](#101-让-git-显示颜色)
  - [10.2 忽略特殊文件：.gitignore](#102-忽略特殊文件gitignore)
  - [10.3 配置别名](#103-配置别名)
  - [10.4 配置文件的位置](#104-配置文件的位置)
  - [10.5 搭建 Git 服务器](#105-搭建-git-服务器)
- [第 11 章 图形化工具简介](#第-11-章-图形化工具简介)
- [第 12 章 期末总结与命令速查表](#第-12-章-期末总结与命令速查表)

---

## 第 1 章 Git 简介

### 1.1 什么是版本控制

先看一个几乎所有写文档的人都经历过的场景：

你写了一份方案，叫 `方案.doc`。过了几天想改，又怕改坏，于是复制一份叫 `方案-新版.doc`；又过了几天，变成 `方案-新版2.doc`、`方案-最终版.doc`、`方案-最终版-打死不改.doc`……两周后，你想找回某次删掉的段落，面对一堆文件名完全想不起哪份是哪份。如果这些文件还要发给同事一起改，混乱程度还要再乘以一个系数。

**版本控制系统（Version Control System，VCS）** 就是解决这类问题的工具。它能自动帮你：

- 记录文件每一次改动：改了哪一行、谁改的、什么时间改的、为什么改（提交说明）；
- 随时回退到历史上的任意一个版本，也就是"后悔药"；
- 支持多人并行编辑同一份代码，并把大家的改动合并到一起；
- 对比任意两个版本之间的差异。

版本控制系统能精确跟踪的是**文本文件**的改动，比如 TXT 文件、网页、各种程序源代码——它能告诉你"第 5 行加了一个单词，第 8 行删了一句话"。图片、视频、Word 文档这类**二进制文件**也能放进版本库，但系统只知道"文件从 100KB 变成了 120KB"，无法告诉你具体改了什么内容。所以写代码、写文档请尽量使用纯文本格式（并统一使用 UTF-8 编码）。

> Windows 用户特别注意：不要用系统自带的"记事本"编辑代码文件。记事本保存 UTF-8 文件时会在文件开头自作聪明地加上 BOM（`0xEFBBBF`），可能引发各种莫名其妙的问题。推荐使用 Visual Studio Code、Notepad++ 等编辑器。

### 1.2 Git 的诞生

Git 是目前世界上最先进的**分布式**版本控制系统，诞生于 2005 年，作者是 Linux 内核之父 Linus Torvalds。

背景故事大致是这样的：Linux 内核是开源项目，早年间世界各地的志愿者把源代码补丁通过邮件发给 Linus，由他手工合并。随着参与者越来越多，手工合并难以为继。2002 年起，Linux 社区开始使用商业的分布式版本控制系统 BitKeeper，BitMover 公司授权 Linux 社区免费使用。

2005 年，由于社区成员与 BitMover 公司之间的矛盾，BitKeeper 收回了 Linux 社区的免费使用权。Linus 没有道歉求情，而是自己动手，用 **C 语言** 写出了一个新的分布式版本控制系统——Git。据说从动手到基本可用只用了大约两周时间。一个月后，Linux 内核的源码已经由 Git 管理。

Git 迅速成为最流行的分布式版本控制系统。2008 年，基于 Git 的托管网站 GitHub 上线，无数开源项目（jQuery、PHP、Ruby on Rails 以及后来的 Linux 内核镜像、TensorFlow、Vue.js 等）迁移到 GitHub，Git 也随之普及到全世界。

### 1.3 集中式 vs 分布式

版本控制系统分两大类：**集中式**和**分布式**。这是学习 Git 前最该搞清楚的一个概念。

**集中式版本控制系统**（代表：CVS、SVN）的版本库集中存放在一台中央服务器上。大家干活前先要从服务器把最新代码拉下来，干完活再把自己的修改推回服务器。

集中式的问题很明显：

- **必须联网**。在飞机上、火车上、网络不好的地方，没法提交代码、没法看历史，基本没法干活；
- **速度慢**。所有操作都要和服务器通信，网速慢时一个提交等几分钟；
- **单点故障**。中央服务器硬盘一旦损坏且没有备份，所有人的全部历史记录都会丢失。

**分布式版本控制系统**（代表：Git、Mercurial）没有"中央服务器"的概念。**每台参与者的电脑上都有一份完整的版本库**，包含全部历史记录。你在本地提交、回退、看日志，完全不需要联网，速度极快。

那多人之间如何协作？你改动了文件 A，同事也改动了文件 A，你们只需要把各自的修改**互相推送**给对方，对方电脑上就同时有了你们俩的改动。实际使用中，大家通常还是会找一台电脑（或 GitHub 这样的托管服务）充当"中央服务器"的角色，方便大家交换修改——但它的作用仅仅是"方便交换"，即使这台服务器宕机，任何一台本地电脑上仍然保留着完整的版本库，随时可以恢复。

两者的核心区别总结如下表：

| 对比项 | 集中式（SVN） | 分布式（Git） |
| --- | --- | --- |
| 版本库存放位置 | 只在中央服务器 | 每台电脑都有完整版本库 |
| 离线工作 | 基本不可能 | 完全支持，联网只为交换修改 |
| 速度 | 依赖网络 | 本地操作，极快 |
| 单点故障风险 | 服务器挂掉历史可能全丢 | 任一克隆都可恢复全部历史 |
| 分支能力 | 创建/合并分支很慢 | 秒级完成，日常工作流核心 |

> 补充：集中式系统通常按"差异"存储文件（存每次的改动增量），而 Git 把每次提交看作整个项目文件状态的一次**快照**，对没有改动的文件只保留指向之前内容的链接。理解"快照"这个概念，对后面理解分支、暂存区非常关键。

Git 的文件有三种状态：**已修改（modified）**、**已暂存（staged）**、**已提交（committed）**，分别对应工作区、暂存区、版本库三个区域——第 4 章会详细展开，这里先留个印象。

---

## 第 2 章 安装 Git

### 2.1 在 Linux 上安装

Git 本身就是为 Linux 而生的。先试着输入 `git` 看看系统有没有安装：

```bash
$ git
The program 'git' is currently not installed. You can install it by typing:
sudo apt-get install git
```

像上面这样提示未安装的，直接用包管理器安装：

```bash
# Debian / Ubuntu
$ sudo apt-get update && sudo apt-get install git

# CentOS / RHEL / Fedora
$ sudo dnf install git        # 老版本用 yum install git
```

安装完成后，输入 `git --version` 能看到版本号即成功：

```bash
$ git --version
git version 2.43.0
```

### 2.2 在 macOS 上安装

方法一：安装 Xcode Command Line Tools（推荐）。在终端运行：

```bash
$ xcode-select --install
```

它会同时附带安装 Git。

方法二：使用 [Homebrew](https://brew.sh/)：

```bash
$ brew install git
```

同样用 `git --version` 验证。

### 2.3 在 Windows 上安装

Windows 没有内置 Git。到 Git 官网下载安装包：

- 官网下载地址：https://git-scm.com/download/win
- 国内下载较慢时，可以使用镜像站搜索 "Git for Windows"。

下载后按默认选项一路"下一步"安装即可。安装完成后，在任意文件夹空白处按住 `Shift` 点鼠标右键（或开始菜单中），能找到 **Git Bash** 程序——它提供了一个模拟 Linux 环境的命令行窗口，本教程中的所有命令都可以在 Git Bash 里执行。

> 安装时的几个选项说明：
> - "Adjusting your PATH environment"：选默认的 "Git from the command line and also from 3rd-party software"，这样 Windows 的 CMD / PowerShell 里也能用 git；
> - "Configuring the line ending conversions"（换行符转换）：Windows 默认选 `Checkout Windows-style, commit Unix-style line endings`（`core.autocrlf=true`），保证仓库内统一用 LF，避免跨平台协作时换行符打架。

### 2.4 安装后的身份配置

安装完 Git 后，**必须**先设置你的用户名和邮箱地址——因为 Git 是分布式系统，每台机器都要自报家门，每一次提交（commit）都会把作者信息记录进去：

```bash
$ git config --global user.name "Your Name"
$ git config --global user.email "youremail@example.com"
```

注意两点：

- `--global` 参数表示这台机器上你所有的 Git 仓库都使用这个配置。如果某个项目想使用不同的名字或邮箱（比如公司项目用公司邮箱），在该项目目录下执行**不带** `--global` 的同样命令即可；
- 邮箱建议与你在 GitHub / Gitee 上注册的邮箱一致，这样远程平台能把提交正确关联到你的账号。

查看当前配置：

```bash
$ git config --list        # 查看全部配置
$ git config user.name     # 查看某一项
```

> 小知识：新版 Git（2.28+）初始化仓库时的默认分支名可以由 `init.defaultBranch` 决定。很多平台（如 GitHub）已把默认分支从 `master` 改为 `main`。本教程统一以 `master` 为例讲解（与参考教程一致），二者在使用上没有任何区别，看到 `main` 时直接替换即可。想把本地默认分支也设为 `main`：
>
> ```bash
> $ git config --global init.defaultBranch main
> ```

---

## 第 3 章 创建版本库

**版本库**（Repository，简称"仓库"）可以简单理解成一个目录，这个目录里的所有文件都被 Git 管理：每个文件的修改、删除，Git 都能跟踪，以便任何时刻都可以追踪历史，或在将来某个时刻"还原"。

### 3.1 初始化仓库：git init

第一步，选择一个合适的地方，创建一个空目录：

```bash
$ mkdir learngit
$ cd learngit
$ pwd
/Users/michael/learngit
```

`pwd` 命令用于显示当前所在的目录。

> Windows 用户注意：为了避免各种莫名其妙的问题，**仓库路径（包括所有父目录）中不要包含中文和空格**。比如放在 `D:\dev\learngit` 而不是 `D:\学习资料\我的 git 实验\learngit`。

第二步，通过 `git init` 命令把这个目录变成 Git 可以管理的仓库：

```bash
$ git init
Initialized empty Git repository in /Users/michael/learngit/.git/
```

Git 瞬间就把仓库建好了，并提示这是一个空仓库（empty Git repository）。此时当前目录下多了一个 **`.git`** 目录——这个目录是 Git 用来跟踪管理版本库的核心，**千万不要手动修改或删除里面的文件**，否则仓库就毁了。

`.git` 目录默认是隐藏的，用 `ls -ah`（Windows 资源管理器里勾选"显示隐藏的项目"）才能看见。

> 也不一定非得在空目录里创建仓库——一个已有内容的目录同样可以执行 `git init`，只是里面的文件需要按下面的步骤逐个（或批量）添加到仓库中。

### 3.2 把文件添加到版本库：add + commit

现在编写一个 `readme.txt` 文件，放到 `learngit` 目录下（子目录也行，只要在这个仓库目录内），内容如下：

```text
Git is a version control system.
Git is free software.
```

把一个文件放进 Git 仓库只需要**两步**（比起把大象装进冰箱还少一步）：

**第一步**，用 `git add` 告诉 Git，把文件添加到仓库：

```bash
$ git add readme.txt
```

执行后没有任何输出——这就对了，Unix 的哲学是"没有消息就是好消息"。

**第二步**，用 `git commit` 告诉 Git，把文件提交到仓库：

```bash
$ git commit -m "wrote a readme file"
[master (root-commit) eaadf4e] wrote a readme file
 1 file changed, 2 insertions(+)
 create mode 100644 readme.txt
```

解释一下 `git commit` 的输出：

- `-m` 后面跟的是**本次提交的说明**。说明可以写任意内容，但强烈建议写得有意义（比如 "修复登录页按钮错位问题"），这样以后从历史记录里能方便地找到某次改动；
- `[master (root-commit) eaadf4e]`：当前分支是 `master`，`root-commit` 表示这是仓库的第一次提交，`eaadf4e` 是本次提交的 commit id 的缩写（完整的是一个 40 位的十六进制 SHA-1 值）；
- `1 file changed, 2 insertions(+)`：1 个文件被改动，插入了 2 行（readme.txt 正好两行）；
- `create mode 100644 readme.txt`：新建了普通文件 readme.txt（`100644` 是 Linux 文件权限模式）。

**为什么需要 `add` 和 `commit` 两步？** 因为 `commit` 一次可以提交很多文件，而 `add` 用来挑选"这次要提交哪些文件"。所以你可以多次 `add` 不同的文件，最后一次 `commit` 全部提交：

```bash
$ git add file1.txt
$ git add file2.txt file3.txt
$ git commit -m "add 3 files."
```

也可以用 `git add .` 或 `git add -A` 一次性添加当前目录下所有改动的文件。

### 3.3 疑难解答

**问**：输入 `git add readme.txt`，报错 `fatal: not a git repository (or any of the parent directories): .git`

**答**：除了 `git init`，几乎所有 Git 命令都必须在**仓库目录内**执行。先用 `cd` 进入 `learngit` 目录再操作。

**问**：报错 `fatal: pathspec 'readme.txt' did not match any files`

**答**：要添加的文件必须在当前目录下真实存在。用 `ls`（Windows CMD 用 `dir`）看看文件是不是放错了位置，或者文件名拼写错了。

**小结**

- 初始化仓库：`git init`
- 添加文件到仓库分两步：`git add <file>`（可反复多次）→ `git commit -m "<message>"`

---

## 第 4 章 时光机穿梭

版本控制最核心的能力，就是能回到过去。这一章学习 Git 的"时光机"。

### 4.1 查看状态与差异：status 和 diff

我们已经成功提交了一个 `readme.txt`。现在继续工作，把它改成：

```text
Git is a distributed version control system.
Git is free software.
```

（第一行加了 `distributed` 这个单词。）

运行 `git status` 看看仓库当前的状态：

```bash
$ git status
On branch master
Changes not staged for commit:
  (use "git add <file>..." to update what will be committed)
  (use "git restore <file>..." to discard changes in working directory)
	modified:   readme.txt

no changes added to commit (use "git add" and/or "git commit -a")
```

`git status` 是我们使用频率最高的命令，它让我们**时刻掌握仓库当前的状态**。上面的输出告诉我们：`readme.txt` 被修改过了，但修改还没有被添加到暂存区（`Changes not staged for commit`）。

`git status` 只告诉你"哪个文件被改了"，如果你想知道**具体改了什么内容**——比如你休假两周回来，已经记不清上次怎么改的——用 `git diff`：

```bash
$ git diff readme.txt
diff --git a/readme.txt b/readme.txt
index 46d49bf..9247db6 100644
--- a/readme.txt
+++ b/readme.txt
@@ -1,2 +1,2 @@
-Git is a version control system.
+Git is a distributed version control system.
 Git is free software.
```

`git diff` 顾名思义就是查看 difference，输出是 Unix 通用的 diff 格式：以 `-` 开头的行是删除的内容，以 `+` 开头的行是新增的内容。可以清楚地看到第一行加了 `distributed`。

确认改动无误后，提交它和提交新文件一样是两步。第一步 `git add`：

```bash
$ git add readme.txt
```

执行第二步 `git commit` 之前，可以再运行 `git status` 看看：

```bash
$ git status
On branch master
Changes to be committed:
  (use "git restore --staged <file>..." to unstage)
	modified:   readme.txt
```

`Changes to be committed` 表示：将要被提交的修改包括 `readme.txt`。放心提交：

```bash
$ git commit -m "add distributed"
[master e475afc] add distributed
 1 file changed, 1 insertion(+), 1 deletion(-)
```

提交后再看状态：

```bash
$ git status
On branch master
nothing to commit, working tree clean
```

Git 告诉我们当前没有需要提交的修改，工作区是干净的（working tree clean）。

**小结**

- 随时掌握工作区状态：`git status`
- 查看具体修改内容：`git diff <file>`（对比工作区和暂存区）
- 顺便记住两个进阶用法：`git diff --staged`（对比暂存区和最新提交）、`git diff HEAD -- <file>`（对比工作区和最新提交）

### 4.2 版本回退：log 与 reset

继续练习：再修改一次 `readme.txt`：

```text
Git is a distributed version control system.
Git is free software distributed under the GPL.
```

然后提交：

```bash
$ git add readme.txt
$ git commit -m "append GPL"
```

像这样不断改、不断提交，就相当于打游戏时不断"存档"。哪天改乱了，随时可以从某个存档"读档"重来。

到目前为止，我们一共有 3 个版本：

| 版本 | 说明 | 文件第一行内容 |
| --- | --- | --- |
| 版本 1 | wrote a readme file | Git is a version control system. |
| 版本 2 | add distributed | Git is a distributed version control system. |
| 版本 3 | append GPL | Git is a distributed version control system.（第二行加长） |

**查看提交历史**用 `git log`：

```bash
$ git log
commit 1094adb7b9b3807259d8cb349e7df1d4d6477073 (HEAD -> master)
Author: Michael Liao <askxuefeng@gmail.com>
Date:   Fri May 18 21:06:15 2018 +0800

    append GPL

commit e475afc93c209a690c39c13a46716e8fa000c366
Author: Michael Liao <askxuefeng@gmail.com>
Date:   Fri May 18 21:03:36 2018 +0800

    add distributed

commit eaadf4e385e865d25cc48e7cd24f046d514ee9e8
Author: Michael Liao <askxuefeng@gmail.com>
Date:   Fri May 18 20:59:18 2018 +0800

    wrote a readme file
```

`git log` 按时间**从近到远**列出每次提交，包含 commit id（40 位十六进制，保证分布式环境下多人提交的 id 不冲突）、作者、日期和提交说明。输出太长时按 `q` 退出查看。

嫌输出信息太多，可以用单行模式：

```bash
$ git log --pretty=oneline
1094adb7b9b3807259d8cb349e7df1d4d6477073 (HEAD -> master) append GPL
e475afc93c209a690c39c13a46716e8fa000c366 add distributed
eaadf4e385e865d25cc48e7cd24f046d514ee9e8 wrote a readme file
```

注意输出里的 `(HEAD -> master)`：**`HEAD` 是一个指针，始终指向"当前所在分支的最新提交"**。这就是时光机的"当前位置"。

**开始回退。** Git 中用 `HEAD` 表示当前版本，`HEAD^` 表示上一个版本，`HEAD^^` 表示上上一个版本，往上 100 个版本写 100 个 `^` 太蠢，所以写成 `HEAD~100`。

把版本回退到上一个版本（"add distributed"）：

```bash
$ git reset --hard HEAD^
HEAD is now at e475afc add distributed
```

打开 `readme.txt` 看看，第二行果然变回了 `Git is free software.`，时光倒流成功。

此时再 `git log`，你会发现最新的 "append GPL" 版本**不见了**：

```bash
$ git log --pretty=oneline
e475afc93c209a690c39c13a46716e8fa000c366 (HEAD -> master) add distributed
eaadf4e385e865d25cc48e7cd24f046d514ee9e8 wrote a readme file
```

好比坐着时光机从 2024 年回到了 2020 年，就"看不到"2024 年发生的事了。

### 4.3 重返未来：reflog

万一回退之后又后悔了，想回到 "append GPL" 那个新版本怎么办？只要那个命令行窗口还没关，往上翻，找到 "append GPL" 的 commit id 是 `1094adb...`（你机器上的实际值会不同），于是可以直接指定回到"未来"的某个版本：

```bash
$ git reset --hard 1094a
HEAD is now at 1094adb append GPL
```

**commit id 没必要写全**，写前几位（一般 5 位以上），Git 会自动找到唯一匹配的那个。版本号也不用背，Git 提供了 `git reflog` 记录你的**每一次命令**（包括每次 commit、reset 造成的 HEAD 移动）：

```bash
$ git reflog
e475afc HEAD@{1}: reset: moving to HEAD^
1094adb (HEAD -> master) HEAD@{2}: commit: append GPL
e475afc HEAD@{3}: commit: add distributed
eaadf4e HEAD@{4}: commit (initial): wrote a readme file
```

从 `reflog` 里找到 "append GPL" 的 commit id 是 `1094adb`，就可以随时穿越回去。

**`git reset` 的三个模式**（重要，面试常考）：

```bash
$ git reset --soft <版本>    # 只移动 HEAD 指针，暂存区和工作区都不动
$ git reset --mixed <版本>   # 默认模式：移动 HEAD，并把暂存区重置到指定版本，工作区不动
$ git reset --hard <版本>    # 移动 HEAD，暂存区和工作区都重置到指定版本（彻底回退，改动全丢）
```

| 模式 | HEAD | 暂存区 | 工作区 | 后果 |
| --- | --- | --- | --- | --- |
| `--soft` | 移动 | 不变 | 不变 | 回退后改动处于"已暂存"状态 |
| `--mixed`（默认） | 移动 | 重置 | 不变 | 回退后改动处于"未暂存"状态 |
| `--hard` | 移动 | 重置 | 重置 | 改动全部丢弃，不可恢复（除非用 reflog 找回 commit） |

> 警告：`git reset --hard` 会丢弃工作区和暂存区里**尚未提交**的修改。执行前确认这些修改真的不要了。

**小结**

- 查看提交历史：`git log`（加 `--pretty=oneline` 更简洁）
- 回退到上一个版本：`git reset --hard HEAD^`
- 回退/前进到指定版本：`git reset --hard <commit id前几位>`
- 找回"丢失"的 commit id：`git reflog`

### 4.4 工作区和暂存区

这是 Git 与其他版本控制系统最大的不同之一，必须彻底搞懂。

**工作区（Working Directory）**：就是你电脑上能看到的仓库目录，比如 `learngit` 文件夹。

**版本库（Repository）**：工作区里那个隐藏的 `.git` 目录。版本库中存了很多东西，其中最重要的两个是：

- **暂存区（stage / index）**：临时存放"下一次要提交的修改"的区域；
- **分支指针**：Git 自动创建的第一个分支叫 `master`，以及指向 master 最新提交的指针 `HEAD`。

三者的关系：

```
+------------------+      git add       +------------------+
|                  | -----------------> |                  |
|    工作区         |                    |     暂存区        |
| (Working Dir)    | <----------------- |  (Stage/Index)   |
|                  |  git checkout/     +------------------+
|  你编辑的文件      |  restore 还原             |
+------------------+                            | git commit
                                                v
                                      +------------------+
                                      |      版本库       |
                                      |  master 分支上的  |
                                      |   一个个 commit   |
                                      |  (HEAD 指向最新)  |
                                      +------------------+
```

把文件往 Git 版本库里添加时分两步，对应的就是这张图：

1. `git add` 把文件的修改从**工作区**放到**暂存区**；
2. `git commit` 把**暂存区**的所有内容提交到当前**分支**（master）上，形成一个新的 commit。

创建 commit 后，暂存区就被清空了（严格说不是清空，而是其内容与新 commit 一致），但工作区内容不变。

**动手验证暂存区的存在。** 先对 `readme.txt` 做个修改（比如加一行 `Git has a mutable index called stage.`），再在目录下新建一个 `LICENSE` 文件（内容随意）。然后看状态：

```bash
$ git status
On branch master
Changes not staged for commit:
	modified:   readme.txt

Untracked files:
	LICENSE
```

Git 告诉我们：`readme.txt` 被修改了，而 `LICENSE` 从来没被添加过，状态是 **Untracked**（未跟踪）。现在分两次 `add`，把两个文件都放进暂存区：

```bash
$ git add readme.txt
$ git add LICENSE
$ git status
On branch master
Changes to be committed:
	new file:   LICENSE
	modified:   readme.txt
```

此时暂存区里同时装着两个文件的改动。执行一次 `commit`，把它们一起提交：

```bash
$ git commit -m "understand how stage works"
[master e43a48b] understand how stage works
 2 files changed, 2 insertions(+)
 create mode 100644 LICENSE
```

提交后再 `git status`，工作区又是干净的，因为暂存区里已经没有待提交的内容了。

> 补充：`Untracked`（未跟踪）是文件的第四种状态——从未被 `git add` 过的新文件。一旦被 add 并 commit 后，文件就进入"已跟踪"状态，之后的一切改动都在 Git 的监视之下。

### 4.5 管理修改：Git 跟踪的是修改

理解了暂存区，就能理解 Git 的一个重要设计：**Git 跟踪并管理的是"修改"，而不是文件本身**。

什么是"修改"？新增一行、删除一行、改几个字符、删了又加、甚至新建一个文件——都叫修改。

做个实验，分四步：

**第一步**，修改 `readme.txt`（比如第一行末尾加个单词）；

**第二步**，`git add readme.txt`；

**第三步**，再次修改 `readme.txt`（换个地方再改一处）；

**第四步**，直接 `git commit -m "..."`（注意中间没有再 add），然后 `git status`：

```bash
$ git status
On branch master
Changes not staged for commit:
	modified:   readme.txt
```

咦，明明刚才提交过了，怎么还有改动没提交？因为 **第二次的修改没有 `add` 进暂存区**，而 `git commit` 只负责把**暂存区**的内容提交到分支，所以这次提交只包含了第一次修改，第二次修改还留在工作区。

用 `git diff HEAD -- readme.txt` 可以对比工作区文件与版本库里最新提交的差异，验证第二次修改确实没进去。

结论：每次修改后，如果**不 `add` 到暂存区，就不会被 `commit` 提交**。这就是为什么 Git 强调"add 是挑选本次要提交的修改"的过程。

### 4.6 撤销修改

写代码难免改错。分三种情况，对应三种撤销手段。

**情况一：改乱了工作区，但还没 add**——丢弃工作区的修改，让文件回到"最近一次 commit（或 add）时的状态"：

```bash
# 老命令（Git 2.23 之前）
$ git checkout -- readme.txt

# 新命令（Git 2.23+，推荐，语义更清晰）
$ git restore readme.txt
```

`git checkout -- readme.txt` 里的 `--` 非常重要，没有它就变成了"切换到另一个分支"的意思（下一章讲分支时会细说）。

比如你在 readme.txt 里加了一句 `My stupid boss still prefers SVN.`，提交前觉得不妥，执行上面的命令，这句话就没了，文件恢复到修改前的样子。

**情况二：不但改乱了，还 add 到了暂存区，但还没 commit**——分两步：

```bash
# 第一步：把暂存区的修改撤回到工作区（unstage）
# 老命令：
$ git reset HEAD readme.txt
# 新命令（Git 2.23+）：
$ git restore --staged readme.txt

Unstaged changes after reset:
M	readme.txt

# 第二步：此时回到"情况一"，丢弃工作区修改
$ git restore readme.txt
```

`HEAD` 在这里表示最新的 commit，`git reset HEAD <file>` 的意思是"用最新 commit 的内容重置暂存区里的这个文件"，工作区不受影响——所以那句蠢话还留在工作区，需要再用情况一的命令清掉。

**情况三：已经 commit 了**——用上一节的版本回退：

```bash
$ git reset --hard HEAD^
```

前提是**还没有 push 到远程仓库**。一旦推送到远程，本地回退就解决不了问题了（别人可能已经基于你的提交开发了新东西），这时候应该用 `git revert <commit id>` 生成一个"反向提交"来抵消错误提交，而不是改写历史。

三种情况的记忆口诀：

| 错误程度 | 撤销命令 |
| --- | --- |
| 改在工作区，没 add | `git restore <file>`（旧：`git checkout -- <file>`） |
| 已 add 进暂存区，没 commit | `git restore --staged <file>`（旧：`git reset HEAD <file>`）+ 上一条 |
| 已 commit，没 push | `git reset --hard HEAD^` |
| 已 push 到远程 | `git revert <commit>`（生成反向提交，不改写历史） |

### 4.7 删除文件

在 Git 中，**删除也是一种修改**。

实验：往仓库里新加一个 `test.txt` 并提交：

```bash
$ git add test.txt
$ git commit -m "add test.txt"
```

然后在文件管理器里直接把这个文件删了，或者用命令删除：

```bash
$ rm test.txt
```

此时 Git 知道你删了文件，工作区和版本库不一致了，`git status` 会立刻报告：

```bash
$ git status
On branch master
Changes not staged for commit:
	deleted:    test.txt
```

现在你有两个选择。

**选择一：确实要删。** 那就把这个"删除"也提交进版本库，分两步（和添加文件完全对称）：

```bash
$ git rm test.txt
rm 'test.txt'

$ git commit -m "remove test.txt"
[master d46f35e] remove test.txt
 1 file changed, 1 deletion(-)
 delete mode 100644 test.txt
```

`git rm` 相当于"删文件 + `git add` 这个删除动作"的合体。提交后，文件就从版本库的当前版本中彻底删掉了。

> 补充：如果只想让 Git 停止跟踪某文件、但保留本地文件（比如误提交了编译产物），用 `git rm --cached <file>`。

**选择二：删错了。** 因为版本库里还有，可以轻松地把误删的文件恢复到最新提交时的样子：

```bash
$ git restore test.txt        # 旧命令：git checkout -- test.txt
```

原理和"情况一"一样：用版本库里的版本替换工作区的版本。所以无论工作区是修改还是删除，都可以"一键还原"。

> 注意：这种还原只能恢复到**最近一次 commit** 的状态。如果你改了很多内容还没 commit 就删了，没提交的那部分就真的丢了——这就是"勤提交"的意义。

**本章命令汇总**

```bash
git status                        # 查看仓库状态
git diff <file>                   # 查看工作区与暂存区的差异
git log [--pretty=oneline]        # 查看提交历史
git reflog                        # 查看命令历史（找回丢失的commit）
git reset --hard HEAD^            # 回退到上一版本
git reset --hard <id>             # 穿越到指定版本
git restore <file>                # 丢弃工作区修改（旧：git checkout --）
git restore --staged <file>       # 撤出暂存区（旧：git reset HEAD）
git rm <file>                     # 从版本库删除文件
```

---

## 第 5 章 远程仓库

到目前为止，所有操作都在本地仓库完成。Git 是分布式版本控制系统，同一个 Git 仓库可以分布到不同的机器上：最早只有一台机器有一个原始版本库，此后别的机器可以"克隆"这个原始版本库，且每台机器的版本库都是平等的，没有主次之分。

实际工作中，大家通常找一台 24 小时开机的电脑充当"服务器"，其他人从这个"服务器"仓库克隆一份到自己电脑上，各自把提交推送到服务器仓库，也从服务器拉取别人的提交。

自己搭 Git 服务器当然可行，但学习阶段没必要。世界上有个神奇的网站叫 **GitHub**——它就是提供 Git 仓库托管服务的，注册账号即可免费获得远程仓库。本章以 GitHub 为例讲解远程仓库。

### 5.1 准备工作：注册 GitHub 并配置 SSH Key

本地 Git 仓库和 GitHub 仓库之间的传输通过 **SSH 加密**，所以需要先配置 SSH Key。

**第 1 步：创建 SSH Key。**

打开终端（Windows 下打开 Git Bash），先检查用户主目录下有没有 `.ssh` 目录，以及里面有没有 `id_ed25519` / `id_ed25519.pub`（或老格式的 `id_rsa` / `id_rsa.pub`）：

```bash
$ ls ~/.ssh
```

如果没有，创建 SSH Key（推荐使用更现代、更短更安全的 ed25519 算法）：

```bash
$ ssh-keygen -t ed25519 -C "youremail@example.com"

# 老系统不支持 ed25519 时用 RSA：
$ ssh-keygen -t rsa -b 4096 -C "youremail@example.com"
```

把邮箱换成你自己的，然后一路回车使用默认值即可（ passphrase 密码可以留空）。

完成后，用户主目录的 `.ssh` 目录里会有一对密钥：

- `id_ed25519`：**私钥**，绝不能泄露给任何人；
- `id_ed25519.pub`：**公钥**，可以放心地告诉任何人。

**第 2 步：把公钥添加到 GitHub。**

登录 GitHub → 右上角头像 → Settings → 左侧 "SSH and GPG keys" → "New SSH key"：Title 随便填（比如 "My Laptop"），Key 文本框里**粘贴 `id_ed25519.pub` 文件的全部内容**（注意是 `.pub` 公钥，不是私钥），保存。

查看公钥内容的命令：

```bash
$ cat ~/.ssh/id_ed25519.pub
```

**第 3 步：测试连通性。**

```bash
$ ssh -T git@github.com
Hi yourname! You've successfully authenticated, but GitHub does not provide shell access.
```

看到这句问候就说明配置成功。

**为什么需要 SSH Key？** 因为 GitHub 需要确认"推送代码的人确实是你本人，而不是别人冒充"。Git 支持 SSH 协议，GitHub 只要存了你的公钥，就能通过非对称加密验证你的身份。你可以添加多台电脑的 Key（公司一台、家里一台），每台电脑都能推送。

> 安全提示：GitHub 上免费托管的公开仓库**任何人都能看到**（但只有你能改），切勿把密码、密钥等敏感信息提交进去。私有仓库可以设为 Private，或使用自建 Git 服务器。

### 5.2 添加远程库

场景：你已经在本地建好了 `learngit` 仓库，想在 GitHub 上创建一个对应的远程仓库，让两个仓库**同步**——远程仓库既是备份，也方便别人协作。

**第 1 步：在 GitHub 上创建一个空仓库。**

登录 GitHub → 右上角 "+" → "New repository"：Repository name 填 `learngit`，其余保持默认（**不要**勾选 "Add a README file" 等初始化选项，保持空仓库），点 "Create repository"。

创建后，GitHub 会给出这个仓库的地址，形如：

```
git@github.com:yourname/learngit.git          # SSH 协议地址
https://github.com/yourname/learngit.git      # HTTPS 协议地址
```

**第 2 步：把本地仓库与远程仓库关联。**

在本地的 `learngit` 仓库目录下执行：

```bash
$ git remote add origin git@github.com:yourname/learngit.git
```

注意把 `yourname` 换成你自己的 GitHub 用户名。

- `git remote add`：添加一个远程仓库；
- `origin`：给这个远程仓库起的**名字**，是 Git 的默认习惯叫法（也可以叫别的，但大家都用 origin）；
- 后面是远程仓库地址。

**第 3 步：把本地内容推送到远程仓库。**

```bash
$ git push -u origin master
Enumerating objects: 20, done.
Counting objects: 100% (20/20), done.
Delta compression using up to 8 threads
Compressing objects: 100% (15/15), done.
Writing objects: 100% (20/20), 1.64 KiB | 534.00 KiB/s, done.
Total 20 (delta 5), reused 0 (delta 0)
remote: Resolving deltas: 100% (5/5), done.
To github.com:yourname/learngit.git
 * [new branch]      master -> master
Branch 'master' set up to track remote branch 'master' from 'origin'.
```

- `git push`：把本地分支的内容推送到远程；
- `origin`：推给哪个远程仓库；`master`：推哪个本地分支；
- **`-u` 参数**只在第一次推送时需要：它不但把本地 `master` 推送过去，还会把本地 `master` 和远程 `origin/master` **关联（建立跟踪关系）**，以后的推送和拉取就可以简化命令。

第一次用 SSH 连接 GitHub 时会有如下警告：

```text
The authenticity of host 'github.com (xx.xx.xx.xx)' can't be established.
...
Are you sure you want to continue connecting (yes/no)?
```

输入 `yes` 回车即可。这是 SSH 在确认 GitHub 服务器的指纹，确认过一次后会记入信任名单，以后不再询问。

推送成功后，立刻刷新 GitHub 页面，你会看到远程仓库的内容和本地**一模一样**。

**从此以后，本地提交后想同步到远程，只需：**

```bash
$ git push origin master
```

> 如果你的默认分支叫 `main`，把命令里的 `master` 换成 `main` 即可。

**分布式版本系统的最大好处之一**：分布式版本系统的最大好处之一是在本地工作完全不需要考虑远程库的存在，也就是有没有联网都可以正常工作——有网络的时候，再把本地提交 push 一下。而 SVN 之类的集中式系统，没网就什么都干不了。

### 5.3 从远程库克隆

上面的场景是"先有本地库，后有远程库"。更常见的场景是**反过来**：远程库已经存在（比如你要参与一个项目，或者从零开始一个新项目），把它克隆到本地。

假设我们要在 GitHub 上从零开始一个项目。先在 GitHub 建一个叫 `gitskills` 的仓库，这次勾选 "Add a README file"，让远程库一开始就有内容。

然后用 `git clone` 把它克隆到本地：

```bash
$ git clone git@github.com:yourname/gitskills.git
Cloning into 'gitskills'...
remote: Enumerating objects: 3, done.
remote: Counting objects: 100% (3/3), done.
remote: Total 3 (delta 0), reused 0 (delta 0)
Receiving objects: 100% (3/3), done.
```

Git 会在当前目录下创建一个 `gitskills` 文件夹，里面就是完整的仓库——包括全部提交历史，这就是"分布式"的含义。

```bash
$ cd gitskills
$ ls
README.md
```

**SSH 与 HTTPS 地址的区别。** `git clone` 后面的地址，GitHub 同时支持两种协议：

```bash
# SSH（推荐，配好 Key 后无需密码，速度快）
$ git clone git@github.com:yourname/gitskills.git

# HTTPS（每次可能要验证身份，但穿透防火墙能力好，公司内网有时只能用这个）
$ git clone https://github.com/yourname/gitskills.git
```

HTTPS 除了每次推送需要登录（可配合凭据管理器记住），推送大文件时偶尔超时，日常使用选 SSH 即可。

### 5.4 删除与查看远程库

查看当前关联了哪些远程库：

```bash
$ git remote            # 只显示名字
origin

$ git remote -v         # 显示名字和地址（fetch=拉取, push=推送）
origin  git@github.com:yourname/learngit.git (fetch)
origin  git@github.com:yourname/learngit.git (push)
```

解除本地与远程的绑定关系（只是删除本地配置，**不会**删除 GitHub 上的仓库）：

```bash
$ git remote rm origin
```

想重新绑定，再 `git remote add origin <地址>` 即可。一个本地仓库可以同时关联**多个**远程库（比如同时推送到 GitHub 和 Gitee），只要给它们起不同的名字（`origin`、`gitee`……），第 9 章会演示。

**本章小结**

- 关联远程库：`git remote add origin git@github.com:名字/仓库名.git`
- 首次推送：`git push -u origin master`，之后简化为 `git push origin master`
- 克隆远程库：`git clone <远程地址>`
- 查看/删除远程库：`git remote -v` / `git remote rm origin`

---

## 第 6 章 分支管理

分支是 Git 的又一个杀手级功能。

**分支有什么用？** 假设你要开发一个新功能，需要两周。第一周写了 50%，如果立刻提交到主分支，半成品代码会让别人没法干活；如果两周后一次性提交，又有丢失每天进度的风险。

有了分支就完美了：你创建一条属于自己的分支，别人看不到，你还在原来的分支上正常工作；你在自己分支上想提交就提交，开发完毕后再一次性合并回主分支。既安全，又不影响别人。

其他版本控制系统（如 SVN）也有分支，但创建和切换分支非常慢，导致大家都不爱用。**Git 的分支无论仓库多大，创建、切换、删除都在 1 秒内完成**——因为 Git 的分支本质上只是一个指向 commit 的轻量指针。

### 6.1 创建与合并分支

**先理解原理。** 第 4 章说过，每次提交 Git 都把它们串成一条时间线，这条时间线就是一条分支。目前只有一条分支——`master`。严格说，`HEAD` 指向的是**当前分支**，`master` 指向**该分支的最新提交**，所以 `HEAD -> master` 表示"当前在 master 分支上，位置是其最新提交"。

每次提交，`master` 指针就向前移动一步。当我们创建新分支（比如叫 `dev`）时，Git 只是**新建了一个指针 `dev`**，指向 `master` 当前指向的那个 commit——这就是为什么创建分支是瞬间完成的。

```
创建 dev 分支前：                    创建 dev 分支后：
                                     (只是多了一个指针)
        HEAD                              HEAD
         |                                 |
       master                            master
         |                                 |
         v                                 v
... o---o---o---o   ===>          ... o---o---o---o
                                             ^
                                             |
                                            dev
```

**当我们切换到 `dev` 分支**，Git 只是把 `HEAD` 改为指向 `dev`：

```
        master
          |
          v
... o---o---o---o
                ^
                |
               dev  <--- HEAD
```

之后在 `dev` 上工作并提交，`dev` 指针往前移，而 `master` 指针不动——两条平行宇宙互不干扰：

```
        master
          |
          v
... o---o---o---o---o---o
                    ^
                    |
                   dev  <--- HEAD（dev 领先 master 两个提交）
```

**实战开始。** 创建 `dev` 分支并切换过去：

```bash
# 老命令：一条命令完成"创建 + 切换"
$ git checkout -b dev
Switched to a new branch 'dev'

# 新命令（Git 2.23+，推荐，语义更清晰）
$ git switch -c dev
Switched to a new branch 'dev'
```

`git checkout -b dev` 等价于下面两条命令的组合：

```bash
$ git branch dev      # 创建 dev 分支
$ git checkout dev    # 切换到 dev 分支（新命令：git switch dev）
```

查看当前有哪些分支：

```bash
$ git branch
* dev
  master
```

带 `*` 号的是当前所在分支（即 HEAD 指向的分支）。

现在在 `dev` 分支上正常工作：修改 `readme.txt`（比如加一行 `Creating a new branch is quick.`），然后提交：

```bash
$ git add readme.txt
$ git commit -m "branch test"
[dev b17d20e] branch test
 1 file changed, 1 insertion(+)
```

注意输出里的 `[dev ...]`——这次提交落在了 `dev` 分支上，`dev` 指针前移，而 `master` 纹丝不动。

**切换回 `master` 分支**：

```bash
$ git switch master        # 旧命令：git checkout master
Switched to branch 'master'
```

切换回来后，打开 `readme.txt`——刚才加的那行**不见了**！因为那个提交是在 `dev` 上做的，`master` 还停留在原来的位置。

**把 `dev` 的工作成果合并回 `master`**：

```bash
$ git merge dev
Updating d46f35e..b17d20e
Fast-forward
 readme.txt | 1 +
 1 file changed, 1 insertion(+)
```

`git merge dev` 的意思是"把 `dev` 分支合并到**当前分支**（master）上"。注意输出里的 **`Fast-forward`**（快进）：因为 `dev` 就是 `master` 的直接后继，Git 只需要把 `master` 指针直接指向 `dev` 的最新提交，没有任何冲突：

```
合并前：                     合并后（Fast-forward）：
      master                     master（前移了）
        |                          |
        v                          v
... o---o---o---o---o   ===>  ... o---o---o---o---o
                ^                            ^
                |                            |
               dev                          dev
```

合并完成后，`readme.txt` 里又能看到那行新内容了。

**删除 `dev` 分支**（它已经完成使命）：

```bash
$ git branch -d dev
Deleted branch dev (was b17d20e).

$ git branch
* master
```

删除分支只是删掉 `dev` 这个指针，那些 commit 依然通过 `master` 可达，所以很安全。

**小结：分支的增删改查**

```bash
git branch                  # 查看分支（* 号为当前分支）
git branch <name>           # 创建分支
git switch <name>           # 切换分支（旧：git checkout <name>）
git switch -c <name>        # 创建并切换（旧：git checkout -b <name>）
git merge <name>            # 合并指定分支到当前分支
git branch -d <name>        # 删除分支
```

### 6.2 解决冲突

Fast-forward 只在"一条分支是另一条的直接后继"时才可能发生。真实协作中，两条分支**各自都有新提交**，合并时就可能发生冲突。我们来制造一次冲突并解决它。

**第一步：制造分支上的修改。** 创建并切换到新分支 `feature1`：

```bash
$ git switch -c feature1
```

修改 `readme.txt` 最后一行为：

```text
Creating a new branch is quick AND simple.
```

在 `feature1` 上提交：

```bash
$ git add readme.txt
$ git commit -m "AND simple"
```

**第二步：制造 master 上的修改。** 切回 `master`：

```bash
$ git switch master
```

注意：Git 会提示 `Your branch is ahead of 'origin/master' by 1 commit.` 之类，忽略即可。

把 `readme.txt` 最后一行改成**不一样**的内容：

```text
Creating a new branch is quick & simple.
```

在 `master` 上提交：

```bash
$ git add readme.txt
$ git commit -m "& simple"
```

现在局面是：`master` 和 `feature1` 从同一个 commit 出发，各自向前走了一步，都改了同一文件的同一行：

```
                          master:  & simple
                            |
                            v
... o---o---o---o---o---o---o
                    |
                    o  <--- feature1:  AND simple
```

**第三步：合并，触发冲突。**

```bash
$ git merge feature1
Auto-merging readme.txt
CONFLICT (content): Merge conflict in readme.txt
Automatic merge failed; fix conflicts and then commit the result.
```

`CONFLICT (content)`：readme.txt 存在内容冲突，Git 无法自动合并，**必须人工解决后再提交**。此时 `git status` 也会告诉我们冲突状态：

```bash
$ git status
On branch master
You have unmerged paths.
  (fix conflicts and run "git commit")
Unmerged paths:
	both modified:   readme.txt
```

**第四步：查看并解决冲突。** 直接打开 `readme.txt`，Git 用特殊标记标出了冲突区域：

```text
Git is a distributed version control system.
Git is free software distributed under the GPL.
Git has a mutable index called stage.
Git tracks changes of files.
<<<<<<< HEAD
Creating a new branch is quick & simple.
=======
Creating a new branch is quick AND simple.
>>>>>>> feature1
```

标记的含义：

- `<<<<<<< HEAD` 到 `=======` 之间：**当前分支（master）**的内容；
- `=======` 到 `>>>>>>> feature1` 之间：**被合并分支（feature1）**的内容。

人工编辑，把文件改成你希望合并后的样子（比如保留 `AND simple`），**并删掉所有 `<<<<<<<`、`=======`、`>>>>>>>` 标记行**：

```text
Git is a distributed version control system.
Git is free software distributed under the GPL.
Git has a mutable index called stage.
Git tracks changes of files.
Creating a new branch is quick AND simple.
```

**第五步：提交合并结果。**

```bash
$ git add readme.txt
$ git commit -m "conflict fixed"
[master cf810e4] conflict fixed
```

**第六步：查看分支合并图。**

```bash
$ git log --graph --pretty=oneline --abbrev-commit
*   cf810e4 (HEAD -> master) conflict fixed
|\
| * 14096d0 (feature1) AND simple
* | eacb9b3 & simple
|/
* b17d20e branch test
...
```

`--graph` 用 ASCII 图直观展示分支的分叉与合并，`|`、`\`、`/` 是分支线，`*` 是 commit。

最后删除 `feature1` 分支，收工：

```bash
$ git branch -d feature1
Deleted branch feature1 (was 14096d0).
```

**小结**

- 当 Git 无法自动合并分支时，必须**先解决文件冲突（手工编辑），再 add + commit**，合并才算完成；
- 用 `git log --graph --pretty=oneline --abbrev-commit` 查看分支合并图；
- 如果想在合并中途放弃：`git merge --abort` 可以回到合并前的状态。

### 6.3 分支管理策略：--no-ff

Fast-forward 合并很快，但它有个"缺点"：合并后如果删掉分支，**分支历史信息就丢了**——从 `git log` 里根本看不出曾经有过一条 `dev` 分支，好像所有提交都是直接在 master 上做的一样。

实际团队开发中，通常希望**保留分支历史**（能看出"这批提交是开发某个功能时做的"），这时可以用 `--no-ff` 参数强制禁用快进模式，让 Git 在合并时**生成一个新的 merge commit**：

```bash
$ git switch -c dev
# 修改 readme.txt，提交：
$ git add readme.txt
$ git commit -m "add merge"
$ git switch master

$ git merge --no-ff -m "merge with no-ff" dev
Merge made by the 'recursive' strategy.
 readme.txt | 1 +
 1 file changed, 1 insertion(+)
```

注意：`--no-ff` 合并会产生一个新 commit，所以要加 `-m` 写说明（不加的话 Git 会打开编辑器让你写）。合并后的历史图：

```bash
$ git log --graph --pretty=oneline --abbrev-commit
*   e1e9c68 (HEAD -> master) merge with no-ff
|\
| * f52c633 (dev) add merge
|/
*   cf810e4 conflict fixed
...
```

可以清楚看到一次合并动作：master 上多了一个 merge commit，它有两个父提交。

对比一下两种模式的差异：

```
Fast-forward（快进）：            --no-ff（普通合并）：
合并后 master 直接指过去，         合并生成新 commit，分支结构保留：
看不出有过分支                     能看出"这里曾经并行开发过"

      master                          master
        |                               |
... o---o---o---o                   o---o---M   <--- merge commit
            ^                          \   /
           dev                          o---o   <--- dev 的提交
```

**实际开发中的分支策略**（业界通行做法，务必掌握）：

- **`master`（或 `main`）分支**：应该是**非常稳定**的，仅用来发布新版本，平时不要在上面直接干活；
- **`dev` 分支**：日常开发的集成分支，不稳定，功能做完合并进来，到发布时再把 dev 合并到 master 并打标签；
- **个人/功能分支**：团队成员每个人都在自己的分支（如 `feature-xxx`、`bug-xxx`）上干活，做完后合并到 dev，完事就删。

```
master ─────o───────────────o──────────o───  （只在发布时合并 dev）
                       \           /
dev   ────o────o────o───o───o──────o───o────  （日常集成分支）
              \    /
个人分支 ──────o──o──o──                     （做完即合并、即删）
```

### 6.4 Bug 分支：stash 与 cherry-pick

软件开发中 Bug 无处不在。Git 的分支如此廉价快捷，修 Bug 的标准姿势是：**开一条临时分支修，修完合并，然后删掉**。

但有个经典窘境：你正在 `dev` 分支上开发新功能，代码写了一半（还不能提交），突然接到报告：线上 `master` 有个严重 Bug，必须两小时内修复！手头的工作没法提交，怎么办？

**`git stash`：把当前工作现场"存"起来。**

```bash
$ git status
On branch dev
Changes not staged for commit:
	modified:   readme.txt     # 写了一半的代码，不想提交

$ git stash
Saved working directory and index state WIP on dev: f52c633 add merge

$ git status
On branch dev
nothing to commit, working tree clean
```

`git stash` 把工作区和暂存区里未提交的修改打包藏起来，工作区瞬间变干净，可以放心切换分支。

**然后基于 master 开 Bug 分支修复：**

```bash
$ git switch master
$ git switch -c issue-101
# ...修复 Bug（比如把某处代码改正）...
$ git add readme.txt
$ git commit -m "fix bug 101"
[issue-101 4c805e2] fix bug 101
```

**修完合并回 master，删除 Bug 分支：**

```bash
$ git switch master
$ git merge --no-ff -m "merged bug fix 101" issue-101
$ git branch -d issue-101
```

**回到 dev 恢复工作现场：**

```bash
$ git switch dev
$ git status
On branch dev
nothing to commit, working tree clean     # 咦，我写到一半的代码呢？

$ git stash list                           # 在这里！
stash@{0}: WIP on dev: f52c633 add merge

$ git stash pop                            # 恢复现场并删除这条 stash
On branch dev
Changes not staged for commit:
	modified:   readme.txt
Dropped stash@{0} (f52c633...)
```

`git stash pop` = 恢复 + 删除。也可以用 `git stash apply` 只恢复不删除（然后手动 `git stash drop` 删除）。如果 stash 了好多次，用 `git stash list` 查看列表，再 `git stash apply stash@{1}` 恢复指定的那次。

**最后一步：master 上修的 Bug，dev 分支上也有同样的问题怎么办？**

同一个 Bug 在 master 修了，dev 分支是从修复前的 commit 分出来的，这个 Bug 在 dev 上依然存在。难道要在 dev 上再手动修一遍？不用——Git 提供了 `git cherry-pick`，可以**把某个 commit 的修改"复制"到当前分支**：

```bash
$ git switch dev
$ git cherry-pick 4c805e2        # 4c805e2 是 master 上 "fix bug 101" 的 commit id
[dev 5a5a5a5] fix bug 101
```

Git 会在 dev 分支上自动生成一个新 commit（内容相同，但 commit id 不同）。这样 Bug 在两个分支都修好了，各修各的，互不干扰。

> 思考顺序：为什么推荐**先修 master，再 cherry-pick 到 dev**，而不是反过来？因为 master 是发布分支，先保证线上正确；而且 cherry-pick 要求"先有一个已提交的修复 commit"才能复制。

**小结**

- 保存工作现场：`git stash`；查看：`git stash list`；恢复并清除：`git stash pop`
- 把一个 commit 复制到当前分支：`git cherry-pick <commit id>`

### 6.5 Feature 分支：强制删除

开发新功能的标准流程：为每个功能开一条 `feature-xxx` 分支，完成后合并回 `dev`，然后删除。

但有一种情况：你开发了半天的 `feature-vulcan` 分支，产品突然说"这个功能不要了"。这条分支还没合并过，如果直接删：

```bash
$ git branch -d feature-vulcan
error: The branch 'feature-vulcan' is not fully merged.
If you are sure you want to delete it, run 'git branch -D feature-vulcan'.
```

Git 善意地拒绝：这个分支的提交还没合并到任何地方，删了就找不回来了（这是 `-d` 小写参数的保护机制）。

确认真的不要了，就用大写 `-D` **强制删除**：

```bash
$ git branch -D feature-vulcan
Deleted branch feature-vulcan (was 287773e).
```

**小结**：开发一个 feature 最好新建一个分支；要丢弃一个没有被合并过的分支，用 `git branch -D <name>` 强行删除。

### 6.6 多人协作

多人协作是远程仓库 + 分支管理的综合运用。假设你的同事把 `learngit` 克隆到了他的电脑上：

```bash
$ git clone git@github.com:yourname/learngit.git
```

**默认情况下，他克隆下来后只能看到本地的 `master` 分支。** 用 `git branch` 只能看到 master；但他可以用 `git branch -r`（或 `git branch -a`）看到远程分支：

```bash
$ git branch -a
* master
  remotes/origin/HEAD -> origin/master
  remotes/origin/master
  remotes/origin/dev
```

**基于远程分支创建本地分支**。他要参与 dev 分支的开发，就把远程的 `origin/dev` 拉下来建一个对应的本地 `dev`：

```bash
$ git switch -c dev origin/dev      # 旧命令：git checkout -b dev origin/dev
Switched to a new branch 'dev'
Branch 'dev' set up to track remote branch 'dev' from 'origin'.
```

**然后正常开发、提交、推送：**

```bash
# 修改文件，比如 env.txt
$ git add env.txt
$ git commit -m "add env"
$ git push origin dev
To github.com:yourname/learngit.git
   f52c633..7a5e5dd  dev -> dev
```

**冲突场景来了。** 碰巧你也在本地 dev 分支上修改了同一个文件并先一步/后一步推送：

```bash
$ git push origin dev
To github.com:yourname/learngit.git
 ! [rejected]        dev -> dev (non-fast-forward)
error: failed to push some refs to 'git@github.com:yourname/learngit.git'
hint: Updates were rejected because the tip of your current branch is behind
hint: its remote counterpart.
```

推送被**拒绝**（rejected）：因为远程 dev 上有同事的新提交，你的本地 dev 落后了。解决办法是先用 `git pull` 把远程的最新提交拉下来，在**本地**合并，解决冲突后再推送：

```bash
$ git pull
remote: Enumerating objects: 5, done.
...
Auto-merging env.txt
CONFLICT (content): Merge conflict in env.txt
Automatic merge failed; fix conflicts and then commit the result.
```

（如果 `git pull` 报 `no tracking information` 错，说明本地 dev 没和远程 dev 建立跟踪关系，按提示执行 `git branch --set-upstream-to=origin/dev dev` 后再 pull。）

pull 下来发现合并冲突，处理方法和 6.2 节完全一样：手动编辑冲突文件 → `git add` → `git commit` → 再推送：

```bash
$ git add env.txt
$ git commit -m "fix env conflict"
$ git push origin dev
To github.com:yourname/learngit.git
   7a5e5dd..57c53ab  dev -> dev
```

推送成功，冲突解决完毕。

**多人协作的工作模式总结（重要，背下来）**：

1. 首先，可以尝试用 `git push origin <branch>` 推送自己的修改；
2. 如果推送失败，则说明远程分支比你的本地分支更新（有别人推过代码），先用 `git pull` 把远程的修改拉下来在本地合并；
3. 如果合并有冲突，手动解决冲突，提交；
4. 没有冲突或解决完冲突后，再 `git push origin <branch>` 推送，这次就能成功了。

**小结**

- 查看远程库信息：`git remote -v`
- 从远程克隆时，默认只能看到本地 master；用 `git switch -c dev origin/dev` 创建对应远程分支的本地分支
- 推送失败先 `git pull`（必要时先 `git branch --set-upstream-to=origin/dev dev` 建立跟踪）
- 本地合并解决冲突后再 `git push`

### 6.7 Rebase：变基

先看一个"历史不好看"的场景：多人协作中，你 push 被拒，pull 回来合并，再 push。反复几次后，`git log --graph` 里会出现大量"分叉-合并"的小疙瘩：

```
*   57c53ab (origin/dev) fix env conflict
|\
| * 7a5e5dd add env
* |   7bd91f1 merge & add hello.py
|\|
| * 582d922 add author
* | 8875536 add comment
|/
* d1be385 init hello
```

历史被各种 merge 弄得弯弯绕绕。有没有办法让提交历史变成一条干净的直线？有——**rebase（变基）**。

**rebase 的原理。** 假设你在 `dev` 上提交了 `add author` 和 `add comment`，而同事已经往远程推了 `add env`。执行 `git rebase` 时，Git 做的是：

1. 把你本地 dev 上"领先"的这两个提交**临时摘掉**（存成补丁）；
2. 把 dev 快进到同事的最新提交（`add env`）之后；
3. 把你的两个补丁**按顺序重新应用**上去（重新生成新的 commit，内容相同但 commit id 变了）。

效果：原本"分叉后再合并"的历史，变成了好像你**从一开始就是基于同事最新代码顺序开发的**——一条直线：

```
rebase 前：                        rebase 后：

 o---o---o  (你的两个提交)           o---o---o---o---o
     \                                  ^
      o---o  (同事的提交)           同事的提交 + 你的补丁重放
```

**用法**（以最安全的交互式为例，日常更简单）：

```bash
# 在自己的 feature 分支上，基于 master 变基：
$ git switch feature-x
$ git rebase master

# 或者 pull 时用 rebase 代替 merge（推荐配置成习惯）：
$ git pull --rebase
```

如果 rebase 过程中有冲突：解决冲突 → `git add <file>` → `git rebase --continue`（不是 commit！）；想放弃就 `git rebase --abort` 回到变基前的状态。

**rebase 的好处**：提交历史变成一条干净的直线，review 代码、查找问题、回退都更清晰。

**rebase 的铁律（重要）**：**只对"还没推送出去"的本地提交做 rebase，绝不要 rebase 已经 push 到远程、别人可能正在使用的提交。** 因为 rebase 会生成全新的 commit（id 变了），如果别人基于旧 commit 干活，你们的历史就彻底分叉了，合并将变成灾难。

**小结**

- rebase 可以把本地未推送的分叉历史整理成直线：`git rebase master` 或 `git pull --rebase`
- rebase 会改写 commit id，所以**只对未推送的提交使用**

---

## 第 7 章 标签管理

发布版本时，我们通常给版本库打一个**标签（tag）**。标签唯一确定了打标签时刻的版本，以后任何时候想取这个版本，按标签找就行。

**tag 的本质**：它是指向某个 commit 的指针，跟分支很像；区别是**分支会移动，标签不能移动**（除非你删掉重建）。所以创建、删除标签都是瞬间完成的。

**为什么有 commit 还要 tag？** 因为 commit id 是一串乱码似的十六进制（`6a5819e...`），而版本号 `v1.2` 好记、好说、好沟通："请把上周一发布的 v1.2 打个包"——按 tag 找到对应的 commit 即可。

### 7.1 创建标签

**打普通标签。** 切换到要打标签的分支，然后执行 `git tag <name>`：

```bash
$ git switch master
$ git tag v1.0
```

默认会给**当前分支的最新提交**打标签。查看所有标签：

```bash
$ git tag
v1.0
```

标签按字母序排列，不代表时间先后。

**给历史提交打标签。** 先 `git log --pretty=oneline --abbrev-commit` 找到目标 commit 的 id，然后：

```bash
$ git tag v0.9 f52c633
$ git tag
v0.9
v1.0
```

**创建带说明的标签（附注标签，推荐用于正式发布）：**

```bash
$ git tag -a v0.1 -m "version 0.1 released" 1094adb
```

`-a` 指定标签名，`-m` 指定说明文字。查看标签详情用 `git show`：

```bash
$ git show v0.1
tag v0.1
Tagger: Michael Liao <askxuefeng@gmail.com>
Date:   Fri May 18 22:48:43 2018 +0800

version 0.1 released

commit 1094adb7b9b3807259d8cb349e7df1d4d6477073
...
```

可以看到附注标签里包含了打标签的人、日期和说明。

> 补充：还可以用 `git tag -s <name> -m "..."` 创建 GPG 签名标签，用于需要密码学验证来源的严肃发布场景。

### 7.2 操作标签

**重要前提：标签只存在于本地，不会随 `git push` 自动推送到远程。** 远程相关操作都要显式执行。

**删除本地标签**（打错了就删，反正只是指针）：

```bash
$ git tag -d v0.1
Deleted tag 'v0.1' (was f15b0dd)
```

**推送标签到远程：**

```bash
# 推送单个标签
$ git push origin v1.0
To github.com:yourname/learngit.git
 * [new tag]         v1.0 -> v1.0

# 一次性推送全部本地标签
$ git push origin --tags
```

**删除远程标签**：分两步——先删本地，再删远程：

```bash
$ git tag -d v0.9                     # 第一步：删本地
$ git push origin :refs/tags/v0.9     # 第二步：删远程（推送一个"空"过去覆盖）
# 或者使用更直观的新写法：
$ git push origin --delete v0.9
```

到 GitHub 的 Releases/Tags 页面刷新，标签就没了。

**小结**

- 打标签：`git tag <name>`（默认打在最新 commit）；`git tag <name> <commit id>`（打在指定 commit）
- 附注标签：`git tag -a <name> -m "说明" [<commit id>]`；查看详情：`git show <name>`
- 标签推送：`git push origin <tagname>`；推送全部：`git push origin --tags`
- 删除：本地 `git tag -d <name>`；远程还要 `git push origin --delete <name>`

---

## 第 8 章 使用 GitHub 参与开源项目

GitHub 不仅是代码托管平台，更是全世界开源社区的聚集地。参与一个开源项目的标准流程是 **Fork → Clone → 修改 → Push → Pull Request**。

以著名的前端框架 bootstrap 为例（它的官方仓库是 `twbs/bootstrap`）：

**第 1 步：Fork。** 打开项目主页，点右上角 **"Fork"** 按钮，你的账号下就多了一份完全相同的仓库：`yourname/bootstrap`。注意：你对官方仓库没有推送权限，但对**自己 Fork 的这份**有完全控制权。

**第 2 步：Clone 自己账号下的仓库**（注意是从你自己的账号克隆，不是官方仓库）：

```bash
$ git clone git@github.com:yourname/bootstrap.git
```

**第 3 步：新建分支做修改。** 务必新建分支（如 `fix-xxx`），不要直接改 master：

```bash
$ git switch -c fix-some-bug
# ...修改代码...
$ git add .
$ git commit -m "fix some bug"
$ git push origin fix-some-bug
```

**第 4 步：发起 Pull Request（PR）。** 到 GitHub 上你自己 Fork 的仓库页面，点 "Compare & pull request"，写好标题和说明（修复了什么问题、怎么修的），提交。这个 PR 会出现在官方仓库的 Pull requests 列表里，由项目维护者 review：看上了就会合并（Merge）进官方仓库；看不上会留言讨论或关闭。

> 几点经验：
> - PR 前最好先把官方仓库的最新代码同步到自己的分支（把官方仓库加为另一个 remote，习惯叫 `upstream`，然后 `git fetch upstream && git rebase upstream/master`），减少冲突；
> - 一次 PR 只做一件事（一个 bug 或一个小功能），方便维护者审阅；
> - 如果只是想学习别人的代码而不打算贡献，直接 `git clone` 官方仓库到本地阅读即可——克隆开源仓库不需要任何权限。

> 另一个实用功能：**Watch**（关注项目动态）、**Star**（收藏/点赞项目）、**Fork**（复制一份到自己账号），是 GitHub 仓库页面右上角的三个按钮，号称"GitHub 三连"。

---

## 第 9 章 使用 Gitee（码云）

国内访问 GitHub 有时较慢或不稳定，可以使用国内的 Git 托管服务 [Gitee（码云）](https://gitee.com)。Gitee 的使用方式和 GitHub **几乎完全一致**（都是标准的 Git 远程仓库协议）。

快速上手：

1. 注册 Gitee 账号；
2. 上传 SSH 公钥（头像 → 设置 → SSH 公钥，与 GitHub 的操作一样）；
3. 新建仓库，然后把本地仓库关联到 Gitee。

**同一个本地仓库同时关联 GitHub 和 Gitee**（两边同步备份）：

```bash
# 已有的 origin 指向 GitHub，给 Gitee 起个别名：
$ git remote add gitee git@gitee.com:yourname/learngit.git

$ git remote -v
gitee   git@gitee.com:yourname/learngit.git (fetch)
gitee   git@gitee.com:yourname/learngit.git (push)
origin  git@github.com:yourname/learngit.git (fetch)
origin  git@github.com:yourname/learngit.git (push)
```

推送时分别推：

```bash
$ git push origin master     # 推到 GitHub
$ git push gitee master      # 推到 Gitee
```

> 如果先关联了 Gitee 导致 `origin` 名字被占用，可以 `git remote rm origin` 删掉再重命名，或者用 `git remote rename gitee origin` 直接改名。

---

## 第 10 章 自定义 Git

前面一直用默认配置，本章让 Git 更好用。

### 10.1 让 Git 显示颜色

让命令输出用颜色区分（绿色新增、红色删除、黄色分支名等），默认一般已开启，没有的话手动开启：

```bash
$ git config --global color.ui auto
```

### 10.2 忽略特殊文件：.gitignore

仓库里总有一些文件**不应该提交**：编译产物（`.class`、`.o`、`__pycache__`）、IDE 配置文件（`.idea/`、`.vscode/`）、系统垃圾文件（Windows 的 `Thumbs.db`、macOS 的 `.DS_Store`）、包含密码的配置文件等。

如果不管它们，`git status` 会永远显示一堆 `Untracked files`，很烦；万一哪天 `git add .` 全提交进去就更糟。

**解决办法：在仓库根目录放一个 `.gitignore` 文件**（注意文件名前面有个点），把要忽略的文件/模式写进去，一行一条：

```gitignore
# Windows 系统文件
Thumbs.db
Desktop.ini

# macOS 系统文件
.DS_Store

# 编译产物
*.class
*.o
__pycache__/
dist/

# IDE 配置
.idea/
.vscode/

# 包含敏感信息的本地配置（忽略文件本身，但保留模板）
config_local.py
```

规则语法速览：

- `#` 开头是注释；
- `*.class`：通配符，匹配所有 `.class` 文件；
- `dist/`：以斜杠结尾，忽略整个目录；
- `!important.o`：叹号开头表示**例外**（即使被前面的规则匹配也不忽略）。

`.gitignore` 文件**本身要提交到仓库**，这样团队所有人都共享同一套忽略规则。

**几个配套命令：**

```bash
# 检查某条忽略规则来自 .gitignore 的哪一行（排查"为什么这个文件被忽略了"）
$ git check-ignore -v dist/app.js
.gitignore:8:dist/    dist/app.js

# 某个文件确实需要提交，但被 .gitignore 挡住了？用 -f 强制添加
$ git add -f config_local.py

# 已经提交过的文件，后来才加入 .gitignore，不会自动停止跟踪！
# 需要先把它从跟踪列表移除（保留本地文件）：
$ git rm --cached config_local.py
```

> 省事技巧：GitHub 官方维护了各语言/框架的 `.gitignore` 模板仓库（github.com/github/gitignore），新建仓库时也可以直接选择模板生成。

### 10.3 配置别名

有没有经常敲错 `git status` 的时候？配置**别名（alias）**，让命令变短：

```bash
$ git config --global alias.st status
$ git config --global alias.co checkout
$ git config --global alias.ci commit
$ git config --global alias.br branch
$ git config --global alias.sw switch
```

以后 `git st` 就等于 `git status`，`git ci -m "xxx"` 就等于 `git commit -m "xxx"`。

别名还可以组合复杂命令。一个业界流行的"终极日志别名"：

```bash
$ git config --global alias.lg "log --color --graph --pretty=format:'%Cred%h%Creset -%C(yellow)%d%Creset %s %Cgreen(%cr) %C(bold blue)<%an>%Creset' --abbrev-commit"
```

以后敲 `git lg`，就能看到彩色的、带分支图的、简洁美观的提交历史。

**撤销上次提交的别名**（演示别名也能带参数）：

```bash
$ git config --global alias.unstage "reset HEAD --"
# 用法：git unstage readme.txt  ==  git reset HEAD -- readme.txt

$ git config --global alias.last "log -1"
# 用法：git last  == 显示最近一次提交
```

### 10.4 配置文件的位置

Git 的配置分三级，优先级从高到低：

| 级别 | 文件位置 | 生效范围 |
| --- | --- | --- |
| 仓库级（local） | 当前仓库的 `.git/config` | 只对当前仓库有效 |
| 用户级（global） | `~/.gitconfig`（Windows 在 `C:\Users\你的用户名\.gitconfig`） | 当前用户的所有仓库 |
| 系统级（system） | Git 安装目录下 `etc/gitconfig` | 本机所有用户 |

`git config` 加 `--global` 写入用户级，什么都不加默认写仓库级。同一个配置项，仓库级会覆盖用户级。配置文件就是纯文本 INI 格式，直接打开编辑也可以，比如别名都在 `[alias]` 小节里：

```ini
[user]
	name = Your Name
	email = youremail@example.com
[alias]
	st = status
	co = checkout
	ci = commit
	br = branch
[core]
	autocrlf = true
```

### 10.5 搭建 Git 服务器

公司内网不希望代码放在 GitHub/Gitee 上，可以自己搭 Git 服务器。步骤相当简单（以一台有 SSH 服务的 Linux 机器为例）：

**第 1 步**，安装 Git 并创建一个专门跑 Git 的 `git` 用户：

```bash
$ sudo apt-get install git
$ sudo adduser git
```

**第 2 步**，创建裸仓库（bare repository，只存 Git 数据、没有工作区的仓库）：

```bash
$ sudo git init --bare /srv/sample.git
$ sudo chown -R git:git /srv/sample.git
```

**第 3 步**，把团队成员的 SSH 公钥收集起来，逐行追加到 `git` 用户的 `/home/git/.ssh/authorized_keys` 文件中，这样大家才能免密推送。

**第 4 步**（可选安全加固），禁用 `git` 用户的 shell 登录：编辑 `/etc/passwd`，把 `git` 用户的 shell 改为 `git-shell`，使其只能通过 SSH 使用 Git 命令、不能登录系统。

团队成员克隆使用：

```bash
$ git clone git@服务器IP:/srv/sample.git
```

如果需要图形化管理和权限控制，也可以部署 GitLab（开源、功能类似 GitHub）或 Gitea（轻量级）——它们本质上都是"带 Web 界面的 Git 服务器"。

---

## 第 11 章 图形化工具简介

命令行是 Git 的根本，但图形化工具在**看历史、看分支图、可视化解决冲突**时确实直观。常见的有：

- **SourceTree**（免费，Windows/macOS）：可视化完成 add、commit、push、pull、分支合并等全部操作，适合刚入门时对照理解命令行的每一步；
- **GitHub Desktop**（免费）：GitHub 官方出品，配合 GitHub 使用最简单；
- **VS Code 内置 Git 面板**：左侧"源代码管理"图标，点击文件可查看 diff，输入提交说明按 Ctrl+Enter 提交；安装 GitLens 插件后功能更强；
- **IDE 全家桶**：IntelliJ IDEA、PyCharm 等 JetBrains 系列 IDE 内置的 Git 支持非常完善，合并冲突的三栏视图尤其好用。

建议的学习路径：**先熟练使用命令行**（理解每一步在做什么，换任何工具都不会慌），再按需用图形工具提升效率。图形界面上的每个按钮，背后都对应本章教程里的某条命令。

---

## 第 12 章 期末总结与命令速查表

经过前面的学习，你已经掌握了 Git 日常工作中"充分且必要"的全部内容：

- **本地仓库**：`init` 建库，`add` + `commit` 两步提交，`status`/`diff`/`log` 掌握状态与历史；
- **时光机**：`reset --hard` 回退、`reflog` 找回；理解工作区、暂存区、版本库三个区域；
- **远程仓库**：关联 `origin`、`push`/`pull`/`clone`，GitHub/Gitee 协作；
- **分支**：秒级创建切换，`merge` 合并（fast-forward 与 `--no-ff`），冲突解决，`stash` 暂存现场，`cherry-pick` 复制提交，多人协作的"先 pull 后 push"流程，`rebase` 整理历史；
- **标签**：发布版本打 tag，本地与远程的增删推送；
- **自定义**：`.gitignore`、别名、配置文件。

### 常用命令速查表（Cheat Sheet）

**创建与配置**

```bash
git config --global user.name "名字"      # 配置用户名
git config --global user.email "邮箱"     # 配置邮箱
git init                                 # 初始化仓库
git clone <地址>                          # 克隆远程仓库
```

**日常提交**

```bash
git status                               # 查看状态
git diff [文件]                           # 查看改动
git add <文件> / git add .               # 添加进暂存区
git commit -m "说明"                     # 提交
git log [--pretty=oneline] [--graph]     # 查看历史
git reflog                               # 查看命令历史
```

**撤销与回退**

```bash
git restore <文件>                        # 丢弃工作区修改（旧：checkout --）
git restore --staged <文件>               # 撤出暂存区（旧：reset HEAD）
git reset --hard HEAD^                   # 回退到上一版本
git reset --hard <commit id>             # 回退到指定版本
git revert <commit id>                   # 生成反向提交（已push的用这个）
git rm <文件>                             # 删除文件并提交
```

**远程协作**

```bash
git remote add origin <地址>              # 关联远程库
git remote -v                            # 查看远程库
git push -u origin master                # 首次推送并关联
git push origin <分支>                    # 推送
git pull [--rebase]                      # 拉取并合并
git branch --set-upstream-to=origin/dev dev   # 建立跟踪关系
```

**分支操作**

```bash
git branch                               # 查看分支
git switch -c <分支>                      # 创建并切换（旧：checkout -b）
git switch <分支>                         # 切换分支
git merge <分支>                          # 合并到当前分支
git merge --no-ff -m "说明" <分支>        # 禁用快进合并（保留分支历史）
git branch -d <分支>                      # 删除已合并分支
git branch -D <分支>                      # 强制删除未合并分支
git stash / git stash pop                # 暂存/恢复工作现场
git cherry-pick <commit id>              # 复制某个提交到当前分支
git rebase <分支>                         # 变基（仅用于未推送的提交）
```

**标签操作**

```bash
git tag                                  # 查看标签
git tag <名> [commit id]                 # 打标签
git tag -a <名> -m "说明" [commit id]     # 附注标签
git show <标签名>                         # 查看标签详情
git push origin <标签名> / --tags         # 推送标签
git tag -d <名>                          # 删除本地标签
git push origin --delete <名>            # 删除远程标签
```

**自定义**

```bash
git config --global alias.st status      # 配置别名
git check-ignore -v <文件>               # 检查忽略规则
git add -f <文件>                        # 强制添加被忽略的文件
git rm --cached <文件>                   # 停止跟踪但保留本地文件
```

### 最后的学习建议

1. **勤提交**：小步快跑，完成一个小改动就 commit，提交说明写清楚"做了什么、为什么"；
2. **勤用分支**：任何新功能、任何 Bug 修复，都先开分支再动手，master 保持随时可发布；
3. **先 pull 后 push**：多人协作时，推送被拒是正常的，pull 合并后再推；
4. **不乱动 `.git` 目录**、**不随便 `--force`**（尤其是 `git push --force`，会覆盖远程历史，团队项目里要极度谨慎）；
5. 遇到没见过的命令，先 `git <命令> --help` 查官方文档，或 `git <命令>` 不带参数看提示——Git 的错误提示通常都会直接告诉你下一步该敲什么。

至此，你已经是一名合格的 Git 用户了。剩下的，就是在日常开发中把这些命令用成本能。

---

> 参考来源：[廖雪峰的 Git 教程](https://liaoxuefeng.com/books/git/introduction/index.html)（史上最浅显易懂的 Git 教程）
