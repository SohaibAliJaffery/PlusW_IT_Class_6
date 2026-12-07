# Personal Profile

A simple, responsive CV/profile site built with Flask and MySQL. The profile page
reads its content from MySQL; on the first start, the app creates its table and
adds Sohaib Ali Jaffery's profile details.

## Run with Docker Compose

You do not need to install or run MySQL on your laptop. Docker Compose starts the
MySQL container, creates the database and application user from the environment
settings, and stores database files in the `mysql_data` Docker volume. The Flask
app creates its table and seeds your profile when it starts.

For EC2, create the environment file on the instance after cloning the repo:

   ```sh
   cp .env.example .env
   nano .env
   ```

Set strong, unique values for both passwords. `.env` is ignored by Git and
excluded from the Docker build context; do not commit it. Then build and start
both containers on EC2:

   ```sh
   docker compose up --build -d
   ```

Check container status with `docker compose ps` and app logs with
`docker compose logs -f app`. The `mysql_data` volume keeps database contents
when containers are recreated. `docker compose down -v` also deletes that data.

Compose connects the app and MySQL over a private bridge network. Only the app's
port 8000 is published to the host; MySQL's port is not exposed publicly. For an
EC2 deployment, allow inbound HTTP traffic to the app port in the instance's
security group, and do not open MySQL's port to the internet.

## Profile content

The app seeds the supplied profile into an empty database. It also upgrades the
original starter schema and replaces its "Your Name" placeholder on startup;
after a real profile record exists, subsequent starts leave it unchanged.
Database connection settings are supplied through the `MYSQL_*` environment
variables in `.env`.

The app also provides `/healthz`, which returns a healthy response only when it
can query MySQL.

## Troubleshooting

If the app container keeps restarting and its logs contain
`'cryptography' package is required for sha256_password or caching_sha2_password
auth methods`, pull the latest repository changes and rebuild the app image.
The app's PyMySQL dependency includes its `rsa` extra for MySQL 8 authentication:

```sh
git pull
sudo docker compose up --build -d
sudo docker compose ps
sudo docker compose logs --tail=100 app
```

The database volume can be kept; do not remove it to resolve this dependency
error.
