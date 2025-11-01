About
Verificação e Download da Certidão Negativa de Débitos (CNDs) das Principais Prefeituras do Brasil em Django Python (BackEnd) e Vue.js (FrontEnd) - Desenvolvimento FullStack

Como rodar (passo-a-passo)

Descompacte o ZIP e abra no VS Code.

Backend (Django + SQLite)

cd django-cnd
python -m venv .venv
source .venv/bin/activate   # Linux/Mac
.venv\\Scripts\\activate    # Windows PowerShell
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver 127.0.0.1:8000


Teste no navegador: http://127.0.0.1:8000/api/cnd/sao_paulo/

Teste logs: http://127.0.0.1:8000/api/logs/

Frontend (Vue)

cd vue-cnd
npm install
npm run dev


Isso abrirá o dev server em http://localhost:5173. A configuração do vite.config.js proxia /api para http://127.0.0.1:8000, então as chamadas do frontend para /api/... irão para o Django.
