# 1. Python obrazini tanlaymiz (yengil versiyasi)
FROM python:3.12-slim

WORKDIR /code

# 3. Kutubxonalar ro'yxatini nusxalaymiz va o'rnatamiz
COPY ./requirements.txt /code/requirements.txt
RUN pip install --no-cache-dir --upgrade -r /code/requirements.txt

# 4. Loyiha kodini nusxalaymiz
COPY . /code/

# 5. FastAPI'ni ishga tushirish buyrug'i
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]