mkdir -p /var/log/gunicorn
mkdir -p /home/ubuntu/main/cnext-college/sitemap
touch /var/log/gunicorn/debug.log
#Run Celery for this project
#nohup celery -A cnext_backend worker -l INFO &

#Run Gunicorn for this project
nohup uwsgi --http :8081 --module cnext_backend.wsgi:application --procname-prefix cnext --workers 4 --threads 2 --harakiri 5000 --max-requests 50000 --http-timeout 5000 --socket myapp.sock --buffer-size 65536 --vacuum --master --enable-threads --logto /var/log/gunicorn/debug.log &
tail -f /var/log/gunicorn/*
