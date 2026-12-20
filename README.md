# Container health checks with Python

A small HTTP service exposes a version and a liveness endpoint. The Docker image runs as a non-root user and checks the endpoint every 15 seconds. This is a local deployment exercise.

```sh
python -m unittest
docker build -t field-monitor .
docker run -d --name field-demo -p 127.0.0.1:8080:8080 -e VERSION=1.0 field-monitor
curl http://localhost:8080/
curl http://localhost:8080/health
docker inspect --format '{{.State.Health.Status}}' field-demo
docker logs field-demo
docker rm -f field-demo
```

After the first successful probe, expect **healthy**. The probe checks HTTP responsiveness only. Unknown routes return 404. For a container platform, use port 8080 and configure the liveness path as /health. No cloud account or deployment is included.
