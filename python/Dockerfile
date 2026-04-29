FROM python:3-alpine as firststage
WORKDIR /myapp/
COPY req.txt .
RUN pip install -r req.txt
COPY . .

FROM firststage as finalstage
RUN pip install --no-cache-dir -r req.txt
COPY . .
CMD ["python", "app.py"]

