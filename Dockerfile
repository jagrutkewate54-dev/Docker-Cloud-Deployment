FROM python:3.12-slim
WORKDIR /app
COPY service.py .
USER 10001
EXPOSE 8080
HEALTHCHECK --interval=15s --timeout=4s CMD ["python","-c","import urllib.request; urllib.request.urlopen('http://localhost:8080/health', timeout=2)"]
CMD ["python", "-u", "service.py"]
