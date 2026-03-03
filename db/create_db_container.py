import docker
import os
from dotenv import load_dotenv

load_dotenv()

def ensure_postgres_container():

    client = docker.from_env()
    container_name = "my_postgres_db"

    DB_NAME = os.getenv("DB_NAME")
    DB_USER = os.getenv("DB_USER")
    DB_PASSWORD = os.getenv("DB_PASSWORD")
    DB_PORT = os.getenv("DB_PORT")

    try:
        container = client.containers.get(container_name)

        if container.status != "running":
            container.start()
            print("PostgreSQL container started")
        else:
            print("PostgreSQL container already running")

    except docker.errors.NotFound:

        print("Creating PostgreSQL container...")

        client.containers.run(
            image="postgres:15",
            name=container_name,
            environment={
                "POSTGRES_USER": DB_USER,
                "POSTGRES_PASSWORD": DB_PASSWORD,
                "POSTGRES_DB": DB_NAME
            },
            ports={"5432/tcp": int(DB_PORT)},
            detach=True
        )

        print("PostgreSQL container created")