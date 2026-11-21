# En la terminal

Las órdenes y las salidas reales que se ven en el vídeo, en orden.

**Windows PowerShell** · `demo_pwd_ls`

```text
pwd
Path
----
C:\Users\leo\curso-python-ia
ls
    Directorio: C:\Users\leo\curso-python-ia

Mode          LastWriteTime Length Name
----          ------------- ------ ----
d----- 12/11/2026     18:20        cinebot
d----- 13/11/2026     19:05        pruebas
-a---- 10/11/2026     17:42    104 about_me.py
-a---- 10/11/2026     17:15     29 hello.py
-a---- 10/11/2026     17:30    112 seconds.py
```

**Windows PowerShell** · `demo_carpetas`

```text
mkdir demo
    Directorio: C:\Users\leo\curso-python-ia

Mode          LastWriteTime Length Name
----          ------------- ------ ----
d----- 19/11/2026     22:04        demo
cd demo
cd ..
PS C:\Users\leo\curso-python-ia> 
```

**macOS · Terminal** · `mac_linux`

```text
% pwd
/Users/leo/curso-python-ia
% ls
about_me.py  cinebot  hello.py  pruebas  seconds.py
```

**Linux · Terminal** · `mac_linux`

```text
$ pwd
/home/leo/curso-python-ia
$ ls
about_me.py  cinebot  hello.py  pruebas  seconds.py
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
git config --global user.email "leo@ejemplo.com"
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
e8161ad (HEAD -> main, origin/main, origin/HEAD) Añade los materiales del nivel 0
4276f8b Añade el README del curso
beff0e0 Primer commit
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
git commit -m "Mis primeras notas"
[main ce7041d] Mis primeras notas
 1 file changed, 3 insertions(+)
 create mode 100644 notes.md
```

**Windows PowerShell** · `historial`

```text
git log --oneline
ce7041d (HEAD -> main) Mis primeras notas
e8161ad (origin/main, origin/HEAD) Añade los materiales del nivel 0
4276f8b Añade el README del curso
beff0e0 Primer commit
```

**Windows PowerShell** · `error_directo`

```text
git commit -m "Películas pendientes"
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
d----- 19/11/2026     22:31        challenges
cp ..\about_me.py challenges
cp ..\seconds.py challenges
git add challenges
git commit -m "Retos del nivel 0"
[main 58e205e] Retos del nivel 0
 2 files changed, 7 insertions(+)
 create mode 100644 challenges/about_me.py
 create mode 100644 challenges/seconds.py
```

**Windows PowerShell** · `ejercicio_log`

```text
git log --oneline
58e205e (HEAD -> main) Retos del nivel 0
55bfa65 Películas pendientes
ce7041d Mis primeras notas
e8161ad (origin/main, origin/HEAD) Añade los materiales del nivel 0
4276f8b Añade el README del curso
beff0e0 Primer commit
```
