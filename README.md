<h1 align="center"><picture><source media="(prefers-color-scheme: dark)" srcset=".github/brand/icon-dark.svg"><img src=".github/brand/icon-light.svg" width="56" height="56" alt=""></picture><br>Frankie Generative Art Gallery</h1>

<p align="center"><b>Explore visual styles, choose what resonates, and turn those choices into interactive P5.js artwork.</b></p>

<p align="center">探索视觉风格，选择打动你的作品，再把这些选择转化为可交互的 P5.js 艺术。</p>

<p align="center"><a href="https://generative-art.songhai.site">Open app / 打开应用</a> · <a href="docs/guide.md">Guide / 指南</a> · <a href="https://github.com/SonghaiFan/frankie-generative-art/issues">Issues</a></p>

<p align="center"><img src="docs/readme/assets/demo.gif" width="760" alt="Frankie Generative Art Gallery — live style archive and p5.js sketch demo"></p>

## From a style to a sketch / 从风格到画布

Every tile in the archive is a live p5.js sketch across curated visual movements (ink wash, Constructivism, Color Field, Glitch, and more):

档案里的每一格都是一段在浏览器中实时运转的 p5.js 动态作品，涵盖多种艺术流派与视觉风格：

- **Pick 1–3 style anchors / 挑选 1–3 个视觉锚点**：Hover through the catalogue to preview lines, color, and motion, then select up to three references that resonate. / 悬停预览线条、色彩与动态，选出一至三个最打动你的风格参考。
- **Reflect on the mix / 回应审美原型与追问**：The server-side generator turns your chosen styles into a poetic aesthetic archetype and a short creative prompt. / 服务端根据所选风格给出诗意审美原型与简短创作追问。
- **Generate three interactive artworks / 一次生成三幅可交互作品**：Turn your response into **pure generative**, **camera-reactive**, and **audio-reactive** p5.js sketches ready to interact with or download. / 将你的回应转化为**纯生成**、**镜头互动**与**声音互动**三幅动态画作，可实时交互并下载保存。

### Screenshots / 界面截图

<table>
  <tr>
    <td width="50%"><img src="docs/readme/assets/archive-current.png" alt="Visual style archive grid with live p5.js tiles"><br>Style archive / 风格档案网格</td>
    <td width="50%"><img src="docs/readme/assets/selection-current.png" alt="Three selected visual style anchors with live previews"><br>Selected anchors / 已选动态锚点</td>
  </tr>
</table>

[Style catalogue / 风格目录](visual_styles/index.ts) · [Generation service / 生成服务](docs/ai-service.md)

## Quick Start / 本地运行

Requires Node.js and npm. Browsing the built-in style archive works without an API key; AI analysis and artwork synthesis require a server-side `OPENAI_API_KEY` (never prefix with `VITE_`).

需要 Node.js 与 npm。浏览内置风格档案无需 API key；启用 AI 分析与作品生成时需配置服务端 `OPENAI_API_KEY`（切勿使用 `VITE_` 前缀）。

```sh
git clone -b simple https://github.com/SonghaiFan/frankie-generative-art.git
cd frankie-generative-art
npm ci
cp .env.example .env.local
npm run dev
```

Environment variables from `.env.example`: `OPENAI_API_KEY` (required for `/api/art`) and `OPENAI_MODEL` (defaults to `gpt-4.1-mini`). Vite runs at `http://127.0.0.1:3000` with local `/api/art` middleware.

`.env.example` 中的环境变量：`OPENAI_API_KEY`（`/api/art` 所需）与 `OPENAI_MODEL`（默认 `gpt-4.1-mini`）。Vite 默认运行于 `http://127.0.0.1:3000` 并挂载本地 `/api/art` 中间件。

## Architecture & Structure / 技术栈与目录结构

Built with React, TypeScript, Vite, p5.js, Framer Motion, and `i18next`, paired with a same-origin `/api/art` serverless endpoint for OpenAI-backed analysis and code synthesis.

采用 React、TypeScript、Vite、p5.js、Framer Motion 与 `i18next` 构建，并通过同源 `/api/art` 服务端接口调用 OpenAI 完成分析与代码生成。

- `components/` — Archive browser, aesthetic analysis view, generative canvas, `P5Renderer`, loading terminal, and language switcher.<br>`components/` — 档案浏览、审美分析视图、生成作品页、`P5Renderer`、加载终端与语言切换组件。
- `visual_styles/` — Built-in visual style definitions and interactive p5.js sketches grouped by category.<br>`visual_styles/` — 按类别组织的内置视觉风格定义与可交互 p5.js 草图。
- `api/` & `server/` — Vercel `/api/art` handler (`api/art.js`), OpenAI client (`server/openai.js`), prompt builders (`server/art-prompts.js`), and Vite dev middleware (`server/vite-api.ts`).<br>`api/` 与 `server/` — Vercel `/api/art` 接口（`api/art.js`）、OpenAI 客户端、提示词构造与 Vite 开发中间件。
- `services/` & `i18n/` — Client API helper (`services/openaiService.ts`) and English/Chinese translations (`i18n/en.json`, `i18n/zh.json`).<br>`services/` 与 `i18n/` — 前端接口封装与中英文文案文件。
- `tests/` & `docs/` — Server AI unit tests (`tests/server-ai.test.mjs`), [AI setup](docs/ai-service.md), and [project guide](docs/guide.md).<br>`tests/` 与 `docs/` — 服务端 AI 单元测试（`tests/server-ai.test.mjs`）、[AI 配置说明](docs/ai-service.md)与[项目指南](docs/guide.md)。

## Development & Testing / 开发与测试

| Command / 命令 | Script / 实际脚本 | Description / 说明 |
| --- | --- | --- |
| `npm run dev` | `vite` | Start Vite dev server on `127.0.0.1:3000` with `/api/art` / 启动本地开发服务器与 `/api/art` |
| `npm run test:ai` | `node --test tests/server-ai.test.mjs` | Run server-side AI handler tests / 运行服务端 AI 接口测试 |
| `npm run build` | `vite build` | Build the production bundle into `dist/` / 构建生产包到 `dist/` |
| `npm run preview` | `vite preview` | Preview the production build locally / 本地预览生产构建结果 |

## Contributing / 参与贡献

1. Fork this repository and create a branch from `simple` (the active default branch).<br>Fork 本仓库并从默认分支 `simple` 创建开发分支。
2. Keep server secrets strictly outside `VITE_` variables and verify changes with `npm run test:ai` and `npm run build`.<br>确保服务端密钥不使用 `VITE_` 前缀，提交前运行 `npm run test:ai` 与 `npm run build` 验证。
3. Open a pull request against `simple` with a clear summary of changes.<br>向 `simple` 分支发起 Pull Request，并简要说明改动内容。

## License / 许可证

Original code is licensed under the [MIT License](LICENSE). Third-party assets retain their own licenses; see [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).

原创代码采用 [MIT 许可证](LICENSE)。第三方素材保留各自许可，详见 [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md)。

---

<!-- series-footer:start -->

<p align="center">
<a href="https://github.com/SonghaiFan/frankie-dictionary"><picture data-monochrome="frankie-dictionary"><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/SonghaiFan/SonghaiFan/main/assets/series/frankie-dictionary-dark.png"><img src="https://raw.githubusercontent.com/SonghaiFan/SonghaiFan/main/assets/series/frankie-dictionary.png" width="32" height="32" alt="Blue Dictionary" title="Blue Dictionary" /></picture></a>&nbsp;
  <a href="https://github.com/SonghaiFan/frankie-mbti"><picture data-monochrome="frankie-mbti"><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/SonghaiFan/SonghaiFan/main/assets/series/frankie-mbti-dark.png"><img src="https://raw.githubusercontent.com/SonghaiFan/SonghaiFan/main/assets/series/frankie-mbti.png" width="32" height="32" alt="Frankie MBTI" title="Frankie MBTI" /></picture></a>&nbsp;
  <a href="https://github.com/SonghaiFan/frankie-cards"><picture data-monochrome="frankie-cards"><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/SonghaiFan/SonghaiFan/main/assets/series/frankie-cards-dark.png"><img src="https://raw.githubusercontent.com/SonghaiFan/SonghaiFan/main/assets/series/frankie-cards.png" width="32" height="32" alt="Frankie Cards" title="Frankie Cards" /></picture></a>&nbsp;
  <a href="https://github.com/SonghaiFan/frankie-onitama"><picture data-monochrome="frankie-onitama"><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/SonghaiFan/SonghaiFan/main/assets/series/frankie-onitama-dark.png"><img src="https://raw.githubusercontent.com/SonghaiFan/SonghaiFan/main/assets/series/frankie-onitama.png" width="32" height="32" alt="Frankie Onitama" title="Frankie Onitama" /></picture></a>&nbsp;
  <a href="https://github.com/SonghaiFan/frankie-owspace-api"><picture data-monochrome="frankie-owspace-api"><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/SonghaiFan/SonghaiFan/main/assets/series/frankie-owspace-api-badge-dark.png"><img src="https://raw.githubusercontent.com/SonghaiFan/SonghaiFan/main/assets/series/frankie-owspace-api-badge.png" width="32" height="32" alt="OWSPACE Archive" title="OWSPACE Archive · API" /></picture></a>&nbsp;
  <a href="https://github.com/SonghaiFan/frankie-poker"><picture data-monochrome="frankie-poker"><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/SonghaiFan/SonghaiFan/main/assets/series/frankie-poker-dark.png"><img src="https://raw.githubusercontent.com/SonghaiFan/SonghaiFan/main/assets/series/frankie-poker.png" width="32" height="32" alt="Frankie Poker" title="Frankie Poker" /></picture></a>&nbsp;
  <a href="https://github.com/SonghaiFan/frankie-werewolf"><picture data-monochrome="frankie-werewolf"><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/SonghaiFan/SonghaiFan/main/assets/series/frankie-werewolf-dark.png"><img src="https://raw.githubusercontent.com/SonghaiFan/SonghaiFan/main/assets/series/frankie-werewolf.png" width="32" height="32" alt="Werewolf Local" title="Werewolf Local" /></picture></a>&nbsp;
  <a href="https://github.com/SonghaiFan/frankie-guitar"><picture data-monochrome="frankie-guitar"><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/SonghaiFan/SonghaiFan/main/assets/series/frankie-guitar-dark.png"><img src="https://raw.githubusercontent.com/SonghaiFan/SonghaiFan/main/assets/series/frankie-guitar.png" width="32" height="32" alt="Frankie Guitar" title="Frankie Guitar" /></picture></a>&nbsp;
  <a href="https://github.com/SonghaiFan/frankie-generative-art"><picture data-monochrome="frankie-generative-art"><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/SonghaiFan/SonghaiFan/main/assets/series/frankie-generative-art-dark.png"><img src="https://raw.githubusercontent.com/SonghaiFan/SonghaiFan/main/assets/series/frankie-generative-art.png" width="32" height="32" alt="Frankie Generative Art Gallery" title="Frankie Generative Art Gallery" /></picture></a>&nbsp;
  <a href="https://github.com/SonghaiFan/frankie-brain"><picture data-monochrome="frankie-brain"><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/SonghaiFan/SonghaiFan/main/assets/series/frankie-brain-dark.png"><img src="https://raw.githubusercontent.com/SonghaiFan/SonghaiFan/main/assets/series/frankie-brain.png" width="32" height="32" alt="Frankie Brain" title="Frankie Brain" /></picture></a>&nbsp;
  <a href="https://github.com/SonghaiFan/frankie-stocks"><picture data-monochrome="frankie-stocks"><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/SonghaiFan/SonghaiFan/main/assets/series/frankie-stocks-dark.png"><img src="https://raw.githubusercontent.com/SonghaiFan/SonghaiFan/main/assets/series/frankie-stocks.png" width="32" height="32" alt="Frankie Stocks" title="Frankie Stocks" /></picture></a>&nbsp;
  <a href="https://github.com/SonghaiFan/frankie-tarot-api"><picture data-monochrome="frankie-tarot-api"><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/SonghaiFan/SonghaiFan/main/assets/series/frankie-tarot-api-dark.png"><img src="https://raw.githubusercontent.com/SonghaiFan/SonghaiFan/main/assets/series/frankie-tarot-api.png" width="32" height="32" alt="Frankie Tarot API" title="Frankie Tarot · API" /></picture></a>&nbsp;
  <a href="https://github.com/SonghaiFan/frankie-goal"><picture data-monochrome="frankie-goal"><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/SonghaiFan/SonghaiFan/main/assets/series/frankie-goal-dark.png"><img src="https://raw.githubusercontent.com/SonghaiFan/SonghaiFan/main/assets/series/frankie-goal.png" width="32" height="32" alt="Frankie Goal" title="Frankie Goal" /></picture></a>
</p>

<p align="center"><sub>Frankie series · Made by <a href="https://github.com/SonghaiFan">Songhai Fan</a></sub></p>

<!-- series-footer:end -->

<p align="right"><picture><source media="(prefers-color-scheme: dark)" srcset=".github/brand/signature-dark.svg"><img src=".github/brand/signature-light.svg" width="90" alt="Frankie"></picture></p>
