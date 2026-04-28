# Build script for Windows and Azure DevOps classic editor
python -m pip install --upgrade pip
pip install -r requirements.txt
python -m pytest tests
python -m compileall src app.py
