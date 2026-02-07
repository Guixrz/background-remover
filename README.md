<h1 align="center" style="font-weight: bold;">Background remove API 💻</h1>

<p align="center">
 <a href="#technologies">Technologies</a> • 
 <a href="#started">Getting Started</a> • 
 <a href="#contribute">Contribute</a>
</p>

<p align="center">
    <b>an application to remove the background from images, using Python as the back-end and libraries that handle image cropping.</b>
</p>

<h2 id="technologies">💻 Technologies</h2>

- **Python 3.13**
- **FastAPI** (High-performance web framework)
- **Rembg** (AI for background removal)
- **Pillow** (Image processing)

<h2 id="started">🚀 Getting started</h2>

<h3>Pre-requisites</h3>

- [python](https://github.com/python/)
- [Git](https://git-scm.com/)

<h3>Cloning</h3>

```bash
git clone https://github.com/Guixrz/background-remove.git
cd background-remove
```

<h3>Starting</h3>

Create and activate the virtual environment:

```bash
python -m venv env
source backend/env/Scripts/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Start the server:

```bash
uvicorn backend.api.main:app --reload
```

<h2 id="contribute">📫 Contribute</h2>

Contributions are always welcome! If you have an idea to improve the snippet or the API:

1. **Fork** the project.
2. Create a branch for your modification: `git checkout -b feature/my-improvement`.
3. **Commit** your changes: `git commit -m 'feat: my new feature'`.
4. **Push** to the branch: `git push origin feature/my-improvement`.
5. Open a **Pull Request**.

<h3>Documentations that might help</h3>

[📝 How to create a Pull Request](https://www.atlassian.com/br/git/tutorials/making-a-pull-request)

[💾 Commit pattern](https://gist.github.com/joshbuchea/6f47e86d2510bce28f8e7f42ae84c716)