```bash
docker build -t slack-api-app .
```

```bash
docker run -p 8000:8000 --env-file .env pager
```