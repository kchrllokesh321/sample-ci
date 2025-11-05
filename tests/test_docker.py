# tests/test_docker.py
import docker
import requests
import time

def test_docker_image():
    client = docker.from_env()

    # Build the Docker image
    image, _ = client.images.build(path=".", tag="test-image")

    # Run the Docker container
    container = client.containers.run(image.id, detach=True, ports={"8000/tcp": 8000})

    time.sleep(2)  # Give the server a moment to start

    try:
        # Check if the container is running
        container.reload()
        assert container.status == "running"

        # Make a request to the server
        response = requests.get("http://localhost:8000")
        assert response.status_code == 200
        assert response.text == "Hello from CI-built Docker image!"
    finally:
        # Stop and remove the container
        container.stop()
        container.remove()
