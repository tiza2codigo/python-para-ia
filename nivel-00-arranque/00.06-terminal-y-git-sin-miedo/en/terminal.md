# In the terminal

The commands and real outputs shown in the video, in order.

**Windows PowerShell** · `demo_pwd_ls`

```text
pwd
Path
----
C:\Users\leo\curso-python-ia
ls
    Directory: C:\Users\leo\curso-python-ia

Mode          LastWriteTime Length Name
----          ------------- ------ ----
d----- 11/12/2026   6:20 PM        cinebot
d----- 11/13/2026   7:05 PM        playground
-a---- 11/10/2026   5:42 PM    106 about_me.py
-a---- 11/10/2026   5:15 PM     29 hello.py
-a---- 11/10/2026   5:30 PM    105 seconds.py
```

**Windows PowerShell** · `demo_carpetas`

```text
mkdir demo
    Directory: C:\Users\leo\curso-python-ia

Mode          LastWriteTime Length Name
----          ------------- ------ ----
d----- 11/19/2026  10:04 PM        demo
cd demo
cd ..
PS C:\Users\leo\curso-python-ia> 
```

**macOS · Terminal** · `mac_linux`

```text
% pwd
/Users/leo/curso-python-ia
% ls
about_me.py  cinebot  hello.py  playground  seconds.py
```

**Linux · Terminal** · `mac_linux`

```text
$ pwd
/home/leo/curso-python-ia
$ ls
about_me.py  cinebot  hello.py  playground  seconds.py
```

**Windows PowerShell** · `instalar_git`

```text
winget install --id Git.Git -e --source winget
…
git --version
git version 2.55.0.windows.3
```

**Windows PowerShell** · `config_git`

```text
git config --global user.name "Leo"
git config --global user.email "leo@example.com"
git config user.name
Leo
```

**Windows PowerShell** · `init_o_clone`

```text
cd demo
git init
Initialized empty Git repository in C:/Users/leo/curso-python-ia/demo/.git/
cd ..
```

**Windows PowerShell** · `clonar`

```text
git clone https://github.com/tiza2codigo/python-para-ia
Cloning into 'python-para-ia'...
remote: Enumerating objects: 10, done.
remote: Total 10 (delta 0), reused 10 (delta 0), pack-reused 0 (from 0)
Receiving objects: 100% (10/10), done.
cd python-para-ia
git log --oneline
eae46bb (HEAD -> main, origin/main, origin/HEAD) Add level 0 materials
23c8e68 Add the course README
75f8846 First commit
```

**Windows PowerShell** · `notas_status`

```text
git status
On branch main
Your branch is up to date with 'origin/main'.

Untracked files:
  (use "git add <file>..." to include in what will be committed)
        notes.md

nothing added to commit but untracked files present (use "git add" to track)
```

**Windows PowerShell** · `add_commit`

```text
git add notes.md
git status
On branch main
Your branch is up to date with 'origin/main'.

Changes to be committed:
  (use "git restore --staged <file>..." to unstage)
        new file:   notes.md
git commit -m "My first notes"
[main 10742ac] My first notes
 1 file changed, 3 insertions(+)
 create mode 100644 notes.md
```

**Windows PowerShell** · `historial`

```text
git log --oneline
10742ac (HEAD -> main) My first notes
eae46bb (origin/main, origin/HEAD) Add level 0 materials
23c8e68 Add the course README
75f8846 First commit
```

**Windows PowerShell** · `error_directo`

```text
git commit -m "Movies to watch"
On branch main
Your branch is ahead of 'origin/main' by 1 commit.
  (use "git push" to publish your local commits)
Untracked files:
  (use "git add <file>..." to include in what will be committed)
        watchlist.md
nothing added to commit but untracked files present (use "git add" to track)
```

**Windows PowerShell** · `ejercicio_solucion`

```text
mkdir challenges
d----- 11/19/2026  10:31 PM        challenges
cp ..\about_me.py challenges
cp ..\seconds.py challenges
git add challenges
git commit -m "Level 0 challenges"
[main 60b630f] Level 0 challenges
 2 files changed, 7 insertions(+)
 create mode 100644 challenges/about_me.py
 create mode 100644 challenges/seconds.py
```

**Windows PowerShell** · `ejercicio_log`

```text
git log --oneline
60b630f (HEAD -> main) Level 0 challenges
066a116 Movies to watch
10742ac My first notes
eae46bb (origin/main, origin/HEAD) Add level 0 materials
23c8e68 Add the course README
75f8846 First commit
```
