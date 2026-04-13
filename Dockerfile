FROM python:3.14-alpine

WORKDIR /usr/src/app

COPY . .

RUN pip install --no-cache-dir \
  --trusted-host pypi.org \
  --trusted-host files.pythonhosted.org \
  --trusted-host pypi.python.org \
  -r requirements.txt

CMD fastapi dev --host 0.0.0.0 --port $APP_PORT
