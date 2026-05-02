import docker

client = docker.from_env()

def get_containers():
    return client.containers.list()

def get_logs(container_name, tail=50):
    try:
        container = client.containers.get(container_name)
        logs = container.logs(tail=tail).decode('utf-8')
        return logs
    except Exception as e:
        return f"Error fetching logs: {str(e)}"

def read_dockerfile(path="./Dockerfile"):
    try:
        with open(path, 'r') as file:
            return file.read()
    except Exception as e:
        return f"Error reading Dockerfile: {str(e)}"

def get_container_stats(container_name):
    try:
        container = client.containers.get(container_name)
        stats = container.stats(stream=False)
        return {
            "cpu": stats["cpu_stats"],
            "memory": stats["memory_stats"],
            "status": container.status
        }
    except Exception as e:
        return f"Error: {str(e)}"
    

