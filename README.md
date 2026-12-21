# Play Mode

A website where students learn to make games in Unity, from creating a project to characters, guns, enemies, animation, menus and a finished game. Working title. It is the Unity companion to [Key of C#](https://naturallmgw.github.io/key-of-csharp/): lessons here link to the C# modules there that explain each language idea.

## Run it on your computer

```sh
npm install
npm run dev
```

Then open the address it prints (it ends in `/play-mode/`).

## How it's organised

- `src/data/curriculum.js`: the course map. Seven worlds of modules, each with its topics, what students build, its lesson (if written) and the Key of C# modules behind it.
- `src/data/videos.js`: every YouTube video the lessons show, with its channel. Only videos listed here can be used.
- `src/pages/lessons/*.mdx`: one file per lesson. The frontmatter sets the title, world, module, main video and extra videos.
- `src/components/`: `Script` (a C# script with its file name), `Steps` (editor steps), `Video`, `Fig`, `Callout`, `Quiz`.
- `tools/figs/*.py`: scripts that draw the lesson figures into `src/figs/`.
- `tools/check.py`: compiles every lesson's scripts as C# 9 against `tools/stubs/Unity.cs` (a hand-written model of the Unity API), and checks figures, quizzes and video ids. Needs the .NET SDK.

## Publishing

Every push to `main` builds the site and publishes it with GitHub Pages (see `.github/workflows/deploy.yml`).
