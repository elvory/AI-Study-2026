---
tags:
  - 主题/Git
  - 类型/知识笔记
aliases:
  - Git 进阶指令
  - Git 进阶
---

# Git 进阶指令与实践

会提交和推送之后，先练三件事：**看懂当前状态、判断怎么合并、改错之后找得回来**。下面的命令以 `main` 和 `origin` 为例，实际名称先用 `git branch -vv` 和 `git remote -v` 确认。

## 先看清改动，再决定提交哪些

| 想知道什么 | 指令 |
|---|---|
| 当前分支、未跟踪文件和暂存状态 | `git status -sb` |
| 已跟踪文件中还未暂存的内容 | `git diff` |
| 下一次提交将包含的内容 | `git diff --staged` |
| 同一个文件里只暂存某几处改动 | `git add -p -- 文件名` |
| 查看某次提交改了什么 | `git show 提交号` |
| 看分支关系和提交图 | `git log --graph --oneline --decorate --all` |

整理 Obsidian 目录时，Git 会根据内容相似度识别重命名。工作区先显示旧路径删除、新路径未跟踪很正常。确定 `notes/` 下新增、修改、删除都属于本次整理后，用 `git add -A -- notes/` 暂存这个目录，再用 `git diff --staged --name-status -M` 检查。`R` 表示识别为重命名，改动较大的文件也可能显示为 `D` 和 `A`。如果还改了主题索引，按文件名另行暂存，提交前再看完整暂存区。

## 用分支隔开一项改动

```bash
git switch -c notes/reorganize
# 修改文件，检查差异，暂存并提交
git log --oneline main..HEAD
git push -u origin notes/reorganize
```

`main..HEAD` 列出当前分支有、`main` 没有的提交。第一次推送时 `-u` 设置上游。推送后可以在 GitHub 开 PR，先看文件差异再合并。自己的小练习也可以在本地切回 `main`，用 `git merge --ff-only notes/reorganize` 尝试快进合并。切换分支前看一下 `git status -sb`，因为能兼容的未提交修改有时会一起带过去。

## 同步前判断是领先、落后还是分叉

```bash
git fetch origin
git branch -vv
git rev-list --left-right --count HEAD...origin/main
git log --left-right --graph --oneline HEAD...origin/main
```

`origin/main` 是本地记录的远端分支位置，先 `fetch` 再判断。以上命令用于比较当前 `HEAD` 和 `origin/main`。例如在本地 `main` 上，**计数结果的左边是本地独有提交数，右边是远端独有提交数**。

| 结果 | 含义与下一步 |
|---|---|
| `0 0` | 两边在同一提交上。再用 `git status -sb` 看有没有尚未提交的修改。 |
| `2 0` | 本地有两个待推送提交。先检查 `git log --oneline origin/main..HEAD`。 |
| `0 2` | 本地落后两个提交。工作区干净时可用 `git merge --ff-only origin/main` 更新。 |
| `2 2` | 历史分叉。先看左右各是什么改动，再选 `merge` 或 `rebase`。 |

如果已确认当前分支跟踪正确的上游，也可用 `git pull --ff-only` 把抓取和快进更新合成一步。历史分叉时它会停止。

> [!tip] 遇到 push 被拒绝
> 如果报 `non-fast-forward`，先重新 `fetch`。远端可能在你上次检查后又增加了提交。

## 合并、变基与冲突

- `git merge <branch>` 将另一个分支整合到当前分支。能快进时就移动指针，分叉时通常创建一个合并提交。
- `git rebase origin/main` 把当前分支的独有提交重新应用到 `origin/main` 上。适合整理自己尚未共享的分支，重放的提交会获得新的提交号。
- `git merge --ff-only <branch>` 只允许快进。有分叉就停下来，留给你检查和选择。

遇到冲突先 `git status`。打开冲突文件，决定最终内容并移除冲突标记，保存后 `git add -- 文件名`。用 `git diff --staged` 检查。合并继续用 `git merge --continue`，变基继续用 `git rebase --continue`。如果决定放弃当前操作，分别用 `git merge --abort` 或 `git rebase --abort`。开始前先提交手头工作，或用 `git stash` 存起来，方便中止和恢复。

## 撤销时先确认改动在哪一层

| 你要处理的状态 | 指令 | 结果 |
|---|---|---|
| 已暂存，想移出本次提交 | `git restore --staged -- 文件名` | 移出暂存区，文件里的内容仍在。 |
| 已跟踪，只想丢弃文件中未暂存的改动 | `git restore -- 文件名` | 用暂存区版本覆盖文件。先看 `git diff -- 文件名`。 |
| 最后一次提交还没共享，只要修改提交说明 | `git commit --amend -m "新的说明"` | 替换最后一次提交；运行前确认没有意外暂存的改动。 |
| 一个普通提交已推送，要撤销它的效果 | `git revert 提交号` | 创建新的撤销提交，适合共享历史。 |
| 分支指针移错了，想找回做过的提交 | `git reflog`，再 `git branch rescue/notes 提交号` | 先用 `git show 提交号` 确认内容，再建分支保住它。 |

`reflog` 保存本地引用的移动记录，可以帮你找回曾经提交过的内容。**尚未提交的工作区编辑可能没有可恢复的记录**。

## 再扩一层命令

| 场景 | 指令与用法 |
|---|---|
| 临时切任务 | `git stash push -u -m "WIP: notes"` 保存已跟踪和未跟踪的改动。被忽略的文件仍留在原处。用 `git stash list` 找记录，在 PowerShell 中用 `git stash apply 'stash@{0}'` 恢复。检查成功后再 `git stash drop 'stash@{0}'`。 |
| 把一个修复带到另一条分支 | 切到目标分支后运行 `git cherry-pick 提交号`。它应用该提交的改动，通常产生新提交。 |
| 同一仓库并行做两件事 | `git worktree add -b notes/review ../ai-study-review main` 在相邻目录创建独立工作区。用 `git worktree list` 核对，完成后在外部用 `git worktree remove ../ai-study-review` 清理该工作区。 |
| 找一句话何时进入历史 | `git log -S '关键词' --oneline -- notes/` 搜索改变该字符串出现次数的提交。怀疑文件改过名时，可用 `git log --follow -- 文件路径` 查看单个文件的历史。 |
| 定位哪次提交引入问题 | `git bisect start` 后标记已知坏版本 `git bisect bad 提交号` 与已知好版本 `git bisect good 提交号`。每轮用相同方法验证并标记，结束时运行 `git bisect reset`。 |
| 查为什么文件被忽略 | `git check-ignore -v -- .obsidian/workspace.json` 显示匹配的忽略规则，以及规则来自哪个文件。 |

## 动手练一次冲突和撤销

在 PowerShell 里运行下面的练习。它会创建一个新的临时仓库，并用同一文件的两种改法制造合并冲突。

```powershell
$gitLab = Join-Path $env:TEMP ('git-notes-lab-' + [guid]::NewGuid().ToString('N'))
New-Item -ItemType Directory -Path $gitLab -ErrorAction Stop | Out-Null
Push-Location -LiteralPath $gitLab -ErrorAction Stop
try {
    git init -b main
    if ($LASTEXITCODE -ne 0) { throw '创建练习仓库失败' }
    git config --local user.name 'Git Lab'
    git config --local user.email 'git-lab@example.invalid'
    git config --local commit.gpgsign false

    Set-Content -LiteralPath 'plan.txt' -Value 'plan: draft' -Encoding utf8
    git add -- plan.txt
    git commit -m 'Add initial plan'

    git switch -c notes/review
    Set-Content -LiteralPath 'plan.txt' -Value 'plan: review' -Encoding utf8
    git commit -am 'Add review step'

    git switch main
    Set-Content -LiteralPath 'plan.txt' -Value 'plan: study' -Encoding utf8
    git commit -am 'Add study step'
    git merge notes/review    # 此步预期出现冲突
    git status --short

    Set-Content -LiteralPath 'plan.txt' -Value 'plan: study, then review' -Encoding utf8
    git add -- plan.txt
    git diff --staged
    git commit -m 'Resolve plan conflict'

    Add-Content -LiteralPath 'plan.txt' -Value 'extra: typo' -Encoding utf8
    git commit -am 'Add a line to undo'
    git revert --no-edit HEAD
    Get-Content -LiteralPath 'plan.txt'
    git log --oneline --graph --decorate
} finally {
    Pop-Location
}
```

练完对照三处：冲突时 `plan.txt` 的状态是 `UU`，合并后历史图连起两条分支，执行 `revert` 后文件只保留 `plan: study, then review`，历史里还能看到那次被撤销的提交和对应的撤销提交。

## 关联笔记与参考

- [[Git基础|Git 基础回顾]] · [[maps/Git与开发环境|Git 与开发环境主题入口]]
- [Git 官方手册 · fetch](https://git-scm.com/docs/git-fetch) · [merge](https://git-scm.com/docs/git-merge) · [rebase](https://git-scm.com/docs/git-rebase)
- [Git 官方手册 · restore](https://git-scm.com/docs/git-restore) · [revert](https://git-scm.com/docs/git-revert) · [reflog](https://git-scm.com/docs/git-reflog)
- [Git 官方手册 · stash](https://git-scm.com/docs/git-stash) · [cherry-pick](https://git-scm.com/docs/git-cherry-pick) · [worktree](https://git-scm.com/docs/git-worktree) · [bisect](https://git-scm.com/docs/git-bisect) · [log](https://git-scm.com/docs/git-log)
