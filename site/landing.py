"""Bilingual editorial companion: one App visual, then culture and technology."""
import hashlib, html, json, re, shutil
H = html.escape


def story(zh, source):
    if zh:
        return f'''
<section class="essay-chapter" id="anchors"><h2>先看见一种语言，<br>再追问它从何而来。</h2>
<p class="opening-paragraph">Art Archive 收录的不是同一种东西。构成主义、色域绘画、水墨、负空间、Glitch、Vaporwave，这些名称来自不同的历史、媒介与文化语境。把它们放进同一份档案，是创作上的并置，而不是把它们变成一部统一的艺术史。</p>
<p>当前代码包含 60 个条目，分布在八个模块中。每项都有名称、视觉标签、提示语与一段内置绘图程序。档案中的分组属于项目自身的组织方式；它们为探索提供入口，并不等于学术分类。<a class="citation" href="{source}visual_styles/index.ts">查看风格目录的源代码 ↗</a></p>
<dl class="vocabulary"><div><dt>运动与历史</dt><dd>构成主义不只是一组红黑几何形。MoMA 将它放回 1917 年前后的俄国先锋艺术语境，以及艺术与社会用途的关系中。色域绘画则把大面积色彩带到观看的中心。程序可以借用形式线索，不能代替这些历史。<a class="citation" href="https://www.moma.org/momaorg/shared/flattened_pages/moma_learning/glossary/">MoMA：Constructivism ↗</a><a class="citation" href="https://www.moma.org/momaorg/shared/flattened_pages/moma_learning/glossary/">MoMA：Color Field paintings ↗</a></dd></div>
<div><dt>技法与观看</dt><dd>Chiaroscuro 关乎光与影。它与“负空间”“等轴测”这样的构图或空间概念，共同提醒我们：一个视觉标签可能描述如何看、如何制作，不一定命名一个运动。<a class="citation" href="https://www.metmuseum.org/perspectives/materials-and-techniques-drawing-charcoal">The Met：光影与木炭 ↗</a></dd></div>
<div><dt>数字语汇</dt><dd>Glitch、Vaporwave、Pixelation 与 Low Poly 同样出现在目录里。这里不为它们指定一条统一的历史时间线，而把它们作为可比较的数字视觉参照。内置程序是对这些名称的创意转译，不是历史作品的复原。<a class="citation" href="{source}visual_styles/digital.ts">数字风格模块 ↗</a></dd></div></dl>
<p class="chapter-close">因此，“审美锚点”可以理解为一句话的开头：我被怎样的颜色、节奏或空间吸引？选中的名称与标签，为接下来的创作提示提供材料。</p></section>
<section class="essay-chapter" id="code"><h2>代码不只描述图像。<br>代码也可以让图像发生。</h2>
<p class="opening-paragraph">生成式艺术可以由规则、系统与偶然性参与构成。它并不天然等同于 AI 出图。在这份档案中，内置预览先是一段程序：形状、色彩与时间的关系被写进代码，再由浏览器绘制。<a class="citation" href="https://mobile-api.moma.org/collection/terms/generative-art">MoMA：Generative art ↗</a></p>
<p>p5.js 由 Lauren Lee McCarthy 于 2013 年创建，是面向 Web 语境对 Processing 的重新诠释。它把绘图编程带到 JavaScript 与浏览器中。这种传统让画布既是图像的表面，也是可以持续运行的过程。<a class="citation" href="https://p5js.org/people/">p5.js 的创作者与社区 ↗</a></p>
<figure class="drawing-model"><figcaption>把一个运行中的画面拆开看</figcaption><dl><div><dt><code>setup()</code></dt><dd>开始时运行一次，准备场景。</dd></div><div><dt><code>createCanvas()</code></dt><dd>在页面里建立绘图画布。</dd></div><div><dt><code>draw()</code></dt><dd>反复运行，让画面随时间或输入变化。</dd></div></dl><p class="figure-source">官方参考：<a href="https://p5js.org/reference/p5/setup/">setup</a>、<a href="https://p5js.org/reference/p5/createCanvas/">createCanvas</a>、<a href="https://p5js.org/reference/p5/draw/">draw</a></p></figure>
<p>档案内的预览由项目中已有的 p5.js 程序驱动；它们与后续请求的新生成代码是两种来源。将二者区分开，才能看清：哪些是预先写好的视觉研究，哪些是这一次回应之后才请求的作品。<a class="citation" href="{source}components/GenerativeArt.tsx">预览如何运行 ↗</a></p></section>
<section class="essay-chapter" id="process"><span class="anchor-alias" id="use"></span><h2>从一个参照，<br>到一份可以运行的文档。</h2>
<p class="opening-paragraph">应用把视觉选择转成结构化资料，再经过创意解读、追问与代码生成。这里的“原型”是模型给出的创作性解释，不是经过测量的人格结论。</p>
<figure class="pipeline"><figcaption>当前源码中的创作路径</figcaption><ol><li><h3>视觉资料</h3><p>所选名称与视觉标签，组成请求的起点。</p></li><li><h3>创意解读</h3><p>服务请求一种审美原型、简短解读与追问。</p></li><li><h3>p5.js 代码</h3><p>回应后，应用请求纯生成、摄像头与音频三个版本。</p></li><li><h3>HTML 文档</h3><p>导出当前作品的代码、标题与说明。</p></li></ol></figure>
<p class="source-line"><a href="{source}App.tsx">应用流程</a> · <a href="{source}services/openaiService.ts">请求资料</a> · <a href="{source}api/art.js">生成接口</a></p>
<aside class="portability" id="start"><h3>便携，不等于完全离线。</h3><p>HTML 把当前作品装进一个文档，但仍通过外部 CDN 加载 p5.js、p5.sound 与 ml5，并加载在线字体。重新打开作品仍依赖这些服务；摄像头与麦克风版本也可能请求设备权限。生成可能失败，应用会标明回退示例。<a class="citation" href="{source}App.tsx#L98">HTML 导出的实际实现 ↗</a></p></aside>
<p class="chapter-close">这份介绍停留在作品背后的知识与材料。真正的浏览、选择与创作，留给应用本身。</p></section>'''
    return f'''
<section class="essay-chapter" id="anchors"><h2>A visual language has<br>a life beyond its palette.</h2>
<p class="opening-paragraph">Art Archive brings unlike references together. Constructivism, Color Field, ink wash, negative space, Glitch and Vaporwave belong to different histories, media and cultural contexts. Their proximity here is a creative juxtaposition, not a single history of art.</p>
<p>The current catalogue contains 60 entries across eight source modules. Each pairs a name, visual tags and a prompt with a programmed sketch. These groupings organize this project; they are starting points for exploration rather than an academic classification. <a class="citation" href="{source}visual_styles/index.ts">Read the catalogue source ↗</a></p>
<dl class="vocabulary"><div><dt>Movements & histories</dt><dd>Constructivism is more than red-and-black geometry. MoMA situates it in the Russian avant-garde around 1917 and in a social purpose for art. Color Field painting turns attention toward expansive colour. A sketch can borrow formal cues without reproducing that history. <a class="citation" href="https://www.moma.org/momaorg/shared/flattened_pages/moma_learning/glossary/">MoMA: Constructivism ↗</a><a class="citation" href="https://www.moma.org/momaorg/shared/flattened_pages/moma_learning/glossary/">MoMA: Color Field paintings ↗</a></dd></div>
<div><dt>Techniques & perception</dt><dd>Chiaroscuro concerns light and shadow. Alongside entries such as Negative Space and Isometric, it reminds us that a label can describe a way of seeing or making, rather than name a movement. <a class="citation" href="https://www.metmuseum.org/perspectives/materials-and-techniques-drawing-charcoal">The Met: charcoal and chiaroscuro ↗</a></dd></div>
<div><dt>Digital vocabularies</dt><dd>Glitch, Vaporwave, Pixelation and Low Poly also appear in the catalogue. They are treated here as digital visual references, without imposing one historical timeline. The built-in sketches are creative translations of their labels, not reconstructions of historical works. <a class="citation" href="{source}visual_styles/digital.ts">The digital styles module ↗</a></dd></div></dl>
<p class="chapter-close">An “aesthetic anchor” is the beginning of a sentence: what colour, rhythm or space holds my attention? The selected names and tags supply material for the creative prompt that follows.</p></section>
<section class="essay-chapter" id="code"><h2>Code can describe an image.<br>It can also make one happen.</h2>
<p class="opening-paragraph">Rules, systems and chance can participate in making generative art. The term does not inherently mean an AI image generator. In this archive, a built-in preview begins as a program: relationships between shape, colour and time become instructions for the browser to draw. <a class="citation" href="https://mobile-api.moma.org/collection/terms/generative-art">MoMA: generative art ↗</a></p>
<p>Lauren Lee McCarthy created p5.js in 2013 as a reinterpretation of Processing for the web. It brings drawing-oriented programming into JavaScript and the browser. In this tradition, a canvas can be both a surface for an image and a process that keeps running. <a class="citation" href="https://p5js.org/people/">The people behind p5.js ↗</a></p>
<figure class="drawing-model"><figcaption>A small mental model for a running image</figcaption><dl><div><dt><code>setup()</code></dt><dd>Runs once at the beginning to prepare the scene.</dd></div><div><dt><code>createCanvas()</code></dt><dd>Creates the drawing canvas in the page.</dd></div><div><dt><code>draw()</code></dt><dd>Repeats, allowing the scene to change with time or input.</dd></div></dl><p class="figure-source">Official references: <a href="https://p5js.org/reference/p5/setup/">setup</a>, <a href="https://p5js.org/reference/p5/createCanvas/">createCanvas</a>, <a href="https://p5js.org/reference/p5/draw/">draw</a>.</p></figure>
<p>The archive previews run existing p5.js sketches authored in the project. Newly requested code comes later. Keeping those origins distinct clarifies which images are built-in visual studies and which works are requested after this particular response. <a class="citation" href="{source}components/GenerativeArt.tsx">How the previews run ↗</a></p></section>
<section class="essay-chapter" id="process"><span class="anchor-alias" id="use"></span><h2>From a reference<br>to a running document.</h2>
<p class="opening-paragraph">The application turns visual choices into structured material, then a creative interpretation, a question and code. Its “archetype” is a model's creative reading, not a measured personality conclusion.</p>
<figure class="pipeline"><figcaption>The creative path in the current source</figcaption><ol><li><h3>Visual material</h3><p>Selected names and visual tags form the request's starting point.</p></li><li><h3>Interpretation</h3><p>The service requests an aesthetic archetype, a short reading and a question.</p></li><li><h3>p5.js code</h3><p>After the response, the App requests pure, camera and audio variants.</p></li><li><h3>HTML document</h3><p>The current work is exported with its code, title and explanation.</p></li></ol></figure>
<p class="source-line"><a href="{source}App.tsx">Application flow</a> · <a href="{source}services/openaiService.ts">Request material</a> · <a href="{source}api/art.js">Generation endpoint</a></p>
<aside class="portability" id="start"><h3>Portable is not the same as offline.</h3><p>The HTML contains the current work, but loads p5.js, p5.sound and ml5 from external CDNs, alongside an online font. Reopening it still depends on those services; camera and microphone variants may request device access. Generation can fail, in which case the App labels a fallback example. <a class="citation" href="{source}App.tsx#L98">The actual HTML export ↗</a></p></aside>
<p class="chapter-close">This companion stays with the ideas and materials behind the work. Browsing, choosing and creating belong to the application itself.</p></section>'''


def redesign(repo, out):
    cfg = json.loads((repo/'site/project.json').read_text())
    shutil.copy(repo/'site/landing.css', out/'landing.css')
    shutil.copy(repo/'site/assets/selection-2026-12-02.png', out/'media/selection-recorded.png')
    # Keep previous assets/exporter in source for provenance, outside the editorial narrative.
    revision = hashlib.sha256((repo/'site/landing.css').read_bytes()).hexdigest()[:12]
    source = 'https://github.com/'+cfg['repository']+'/blob/'+cfg['branch']+'/'
    style_count = len(set(re.findall(r'id:\s*"([^"]+)"', '\n'.join(f.read_text() for f in (repo/'visual_styles').glob('*.ts')))))
    for path in [out/'index.html', out/'zh/index.html']:
        zh = path.parent.name == 'zh'; pre = '../' if zh else './'
        page = path.read_text()
        match = re.search(r'<main\b[^>]*>.*?</main>',page,re.S)
        if not match:raise ValueError('Original main missing')
        title = '当视觉文化，<br>成为运行中的代码。' if zh else 'Where visual culture<br>becomes code.'
        intro = 'Art Archive 背后的视觉参照、生成式系统，以及作为画布的浏览器。' if zh else 'Behind Art Archive: visual references, generative systems, and the browser as a canvas.'
        action = '打开应用' if zh else 'Open the App'
        caption = '真实应用画面：已选中的三个内置风格。后文讨论它们背后的知识与技术。' if zh else 'The actual App with three built-in styles selected. The essay follows the ideas and technology behind it.'
        opening = f'''<section class="story-opening"><div class="opening-copy"><h1>{title}</h1><p>{intro}</p><a class="app-link" href="{cfg['app_url']}">{action} <span aria-hidden="true">↗</span></a></div><figure class="opening-visual" id="screens"><img src="{pre}media/selection-recorded.png" alt="{H(caption)}" width="1720" height="1224" fetchpriority="high"><figcaption>{caption}</figcaption></figure></section>'''
        page = page[:match.start()] + '<main id="main" class="shell">'+opening+'<article class="story-essay">'+story(zh,source).replace('60 entries',str(style_count)+' entries').replace('60 个条目',str(style_count)+' 个条目')+'</article></main>'+page[match.end():]
        page = page.replace('<body>','<body class="editorial-story">')
        page = re.sub(r'<script id="anchor-data".*?</script>','',page,flags=re.S)
        page = re.sub(r'<script src="[^"]*demo\.js"[^>]*></script>','',page)
        nav = '<a href="#anchors">'+('视觉文化' if zh else 'Visual culture')+'</a><a href="#code">p5.js</a><a href="#process">'+('生成路径' if zh else 'The pipeline')+'</a>'
        page = re.sub(r'<nav aria-label="[^"]*">.*?(<a href="[^\"]*" lang="en")',lambda m:'<nav aria-label="'+('页面导航' if zh else 'Page navigation')+'">'+nav+m[1],page,count=1,flags=re.S)
        page = re.sub(r'<title>.*?</title>','<title>Art Archive | '+('视觉文化与创意编程' if zh else 'Visual culture & creative coding')+'</title>',page)
        for key in ['description','og:description']:
            page=re.sub(r'<meta (name|property)="'+key+r'" content="[^"]*">',lambda m:'<meta '+m[1]+'="'+key+'" content="'+H(intro,quote=True)+'">',page)
        page = page.replace('</head>',f'<link rel="stylesheet" href="{pre}landing.css?v={revision}"></head>')
        path.write_text(page)
