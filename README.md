<div align="center">
  <img src="assets/hero.svg" alt="JOPHIN765 — building things one project at a time" width="100%">
</div>

<p align="center">
  <a href="#about"><b>ABOUT</b></a>
  &nbsp;·&nbsp;
  <a href="#featured-project"><b>VELVET BLUE</b></a>
  &nbsp;·&nbsp;
  <a href="#other-projects"><b>PROJECTS</b></a>
  &nbsp;·&nbsp;
  <a href="#stack"><b>STACK</b></a>
  &nbsp;·&nbsp;
  <a href="#activity"><b>ACTIVITY</b></a>
</p>

<p align="center">
  <i>I learn by building things —&nbsp;then rebuilding them until they feel right.</i>
  <img src="assets/caret.svg" alt="" width="8" height="13">
</p>

<div align="center">
  <img src="assets/divider.svg" alt="" width="100%">
</div>

## About

I'm Jophin, a Computer Science graduate. Most of what I know about programming came from opening an editor, breaking something, and staying with it until it worked.

I like projects where I can see and hear the result — a player interface that feels right, a database that behaves, a script that saves a boring afternoon. I'm not an expert in any of this. I'm someone who keeps showing up and building, and who still gets a little excited when something finally runs.

- Computer Science graduate
- Working with Python, Django, JavaScript, HTML and CSS
- Used Java and MySQL for coursework and practice
- Usually building late at night, with music on

<details>
<summary><b>How I usually work</b></summary>
<br>

I start with something I would actually use myself, build the smallest version that works, and then spend far too long on the details — spacing, timing, the way a queue should behave.

Most of my learning happens while fixing things I got wrong the first time. I read error messages, trace through code, and try the smallest change that explains the problem.

</details>

<div align="center">
  <img src="assets/divider.svg" alt="" width="100%">
</div>

## Featured Project

### VELVET BLUE

<div align="center">
  <a href="https://github.com/Jophin765/VELVET-BLUE">
    <img src="assets/velvet-blue.svg" alt="VELVET BLUE — a Persona 3 Reload-inspired Windows desktop music player" width="100%">
  </a>
  <sub><b><a href="https://github.com/Jophin765/VELVET-BLUE">JOPHIN765 / VELVET-BLUE</a></b> &nbsp;·&nbsp; Python &nbsp;·&nbsp; Django &nbsp;·&nbsp; JavaScript &nbsp;·&nbsp; PyWebView</sub>
</div>

<br>

VELVET BLUE is my first major personal project. It started because I loved the atmosphere of **Persona 3 Reload** — the impossible blue, the sharp type, the quiet between songs — and wanted a player for my own music that carried a little of that feeling.

It is a local-first Windows music player. The music stays on your machine, the app keeps its own library database, and playback runs through a normal audio element inside a PyWebView desktop window. Django and Waitress serve the app locally, JavaScript runs the player and the interface, and the desktop build is packaged for Windows with its own installer.

<details>
<summary><b>What's inside</b></summary>
<br>

**Library**

- Upload files or scan a whole folder; MP3, WAV, FLAC, M4A and OGG are supported
- Tags, cover art and lyrics are read from the files themselves
- Artists, albums, genres, search, and honest "not tagged" labels instead of invented metadata

**Playing**

- One shared player across the app, with a mini player and an expanded Now Playing screen
- A queue with *Play Next*, *Add to queue*, drag-and-drop and keyboard reordering
- The queue survives restarts and is checked on load, so deleted files never break playback
- Shuffle, repeat, media keys and keyboard shortcuts

**Lyrics and visuals**

- Synced lyrics from an `.lrc` file, from inside the audio file, or from a cached LRCLIB lookup that can be turned off
- Click a lyric line to jump to that moment
- Three visualiser styles driven by the real audio signal, three palettes, and reduced-motion support

**Listening**

- An optional effects chain (low shelf, reverb, damping, stereo width) with a real bypass
- Slowed playback at 0.85× with the pitch preserved
- Local accounts, listening history and statistics across days, weeks, months, hours and genres
- A Windows desktop build with an installer, keeping data in `%LOCALAPPDATA%\VELVET BLUE`

</details>

<br>

> VELVET BLUE is a fan project. It is not affiliated with, sponsored by or endorsed by Atlus or SEGA, and all Persona names and references belong to their owners.

<div align="center">
  <img src="assets/divider.svg" alt="" width="100%">
</div>

## Other Projects

| Project | What it is |
| :-- | :-- |
| **[Saavn Extension](https://github.com/Jophin765/saavn-extension)**<br><sub>TypeScript · Cloudflare Workers</sub> | A Cloudflare Worker that connects JioSaavn to the Echo Music app, serving audio at up to 320 kbps without an API key. Based on Sumit Kolhe's JioSaavn API, adapted for Echo Music and Workers. |
| **[SQL Practice](https://github.com/Jophin765/sql-pratice)**<br><sub>MySQL / MariaDB</sub> | Three practice scripts: a course-management database for filtering and sorting, a hospital schema built on constraints, and a food-delivery database with joins, transactions and aggregates. |
| **[Airline Reservation System](https://github.com/Jophin765/FinalGroupProject)**<br><sub>Java · MySQL · Eclipse</sub> | An academic group project that simulates an airline reservation system: flight search, ticket booking, customer accounts, password recovery and an admin view for managing flights. |

<p align="center">
  <sub>More coursework and experiments live in <a href="https://github.com/Jophin765?tab=repositories">my repositories</a>.</sub>
</p>

<div align="center">
  <img src="assets/divider.svg" alt="" width="100%">
</div>

## Stack

These are the technologies I have actually worked with, and where I used them.

| Tool | Where I've used it |
| :-- | :-- |
| **Python** | The backend, importer and build scripts of VELVET BLUE |
| **Django** | The web application and local server behind VELVET BLUE |
| **JavaScript** | Player logic, queue behaviour, visualisers and interface animation |
| **HTML** | Page structure and templates across my projects |
| **CSS** | Layout, typography and the visual layer |
| **Java** | The Airline Reservation System coursework, built in Eclipse |
| **SQL / MySQL** | Practice scripts, plus the database behind the Java project |
| **Git & GitHub** | Version control, releases and this profile |

<p align="center">
  <sub>Still learning. This list grows when I've actually built something with a tool, not before.</sub>
</p>

<div align="center">
  <img src="assets/divider.svg" alt="" width="100%">
</div>

## Activity

<p align="center">
  <a href="https://github.com/Jophin765">
    <img src="https://github-readme-stats.vercel.app/api?username=Jophin765&show_icons=true&hide_border=true&bg_color=0A1330&title_color=6FD7FF&icon_color=8A6BFF&text_color=C3D3F0&ring_color=2E6BFF&rank_icon=github" width="49%" alt="Jophin765's GitHub statistics">
  </a>
  <a href="https://github.com/Jophin765?tab=repositories">
    <img src="https://github-readme-stats.vercel.app/api/top-langs/?username=Jophin765&layout=compact&langs_count=8&hide_border=true&bg_color=0A1330&title_color=6FD7FF&text_color=C3D3F0" width="41%" alt="Languages used across Jophin765's repositories">
  </a>
</p>

<p align="center">
  <img src="https://github-readme-activity-graph.vercel.app/graph?username=Jophin765&bg_color=0A1330&color=C3D3F0&line=2E6BFF&point=6FD7FF&area=true&area_color=2E6BFF&hide_border=true&custom_title=Contribution%20Activity" width="100%" alt="Jophin765's contribution activity graph">
</p>

<div align="center">
  <img src="assets/divider.svg" alt="" width="100%">
</div>

## A Last Note

I'm still early in this. There is a lot I don't know yet, and a lot of things I've built that I would probably do differently now.

But I like this way of learning — pick something that interests me, build it badly, fix it, and keep going until it's something I'm proud to show. VELVET BLUE is the first project where that actually worked. It won't be the last.

If something here is useful to you, or you just want to talk about a project, my repositories are open.

<div align="center">

<img src="assets/footer.svg" alt="The next project awaits." width="100%">

<sub>Designed and built by me, in midnight blue.</sub>

</div>
