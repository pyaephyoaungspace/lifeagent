git init
git branch -M main
git remote add origin https://github.com/pyaephyoaungspace/lifeagent
git config --global user.name "pyaephyoaungspace"
git config --global user.email "pyaephyoaungspace@gmail.com"

curl --version
git --version
uv --version
source ~/.bashrc

uv python install 3.13
uv python pin 3.13
uv init --package --python 3.13 lifeagent
cd lifeagent
uv sync 
uv add google-genai pydantic pydantic-settings
uv add streamlit sqlmodel httpx apscheduler
uv add --dev pytest pytest.cov ruff
uv tree --depth 1
uv run python
uv run pytest
uv run pytest -v
uv run ruff check .
uv run ruff format .
uv run ruff format --check .
